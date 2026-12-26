#!/usr/bin/env python3
"""Check an STL file before 3D printing it. Python 3.9 or later, standard library only.

Reads one file and prints a report. It opens no network connection and writes no files.

    python3 check_stl.py part.stl
    python3 check_stl.py part.stl --unit in --bed 220 220 250 --min-wall 1.2 --json

Exit code: 0 no errors, 1 errors found, 2 the file could not be read.
"""
import argparse
import json
import math
import random
import struct
import sys

UNITS = {"mm": 1.0, "cm": 10.0, "in": 25.4, "m": 1000.0}


def read_stl(path):
    """Return a list of triangles, each one a tuple of three (x, y, z) points."""
    with open(path, "rb") as f:
        data = f.read()
    if len(data) >= 84:
        count = struct.unpack_from("<I", data, 80)[0]
        if count and 84 + 50 * count <= len(data) <= 84 + 50 * count + 512:
            tris = []
            for i in range(count):
                v = struct.unpack_from("<9f", data, 84 + 50 * i + 12)
                tris.append((v[0:3], v[3:6], v[6:9]))
            return tris
    text = data.decode("ascii", "replace")
    if not text.lstrip().lower().startswith("solid"):
        raise ValueError("not a valid STL: the binary size does not match its triangle count, and it is not ASCII")
    points = []
    for line in text.splitlines():
        word = line.split()
        if len(word) == 4 and word[0].lower() == "vertex":
            points.append((float(word[1]), float(word[2]), float(word[3])))
    if not points or len(points) % 3:
        raise ValueError("ASCII STL without complete triangles")
    return [tuple(points[i:i + 3]) for i in range(0, len(points), 3)]


def sub(a, b):
    return (a[0] - b[0], a[1] - b[1], a[2] - b[2])


def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def dot(a, b):
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def topology(tris, size):
    """Weld vertices, then count edge defects and separate shells."""
    step = max(size * 1e-6, 1e-7)
    ids, faces, dropped = {}, [], 0
    for t in tris:
        k = [ids.setdefault(tuple(round(c / step) for c in p), len(ids)) for p in t]
        if len(set(k)) < 3:
            dropped += 1
            continue
        faces.append(k)
    parent = list(range(len(ids)))

    def root(a):
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a

    edges = {}
    for a, b, c in faces:
        for x, y in ((a, b), (b, c), (c, a)):
            e = edges.setdefault((min(x, y), max(x, y)), [0, 0])
            e[0 if x < y else 1] += 1
            parent[root(x)] = root(y)
    open_edges = sum(1 for f, r in edges.values() if f + r == 1)
    multiple = sum(1 for f, r in edges.values() if f + r > 2)
    flipped = sum(1 for f, r in edges.values() if f + r == 2 and f != r)
    shells = len({root(f[0]) for f in faces})
    return open_edges, multiple, flipped, shells, dropped


def thinnest(tris, normals, areas, samples, seed=1):
    """Sample points on the surface, cast a ray inward and measure the distance to the opposite side."""
    solid = [i for i, a in enumerate(areas) if a > 0]
    if not solid:
        return []
    rnd = random.Random(seed)
    picks = rnd.choices(solid, weights=[areas[i] for i in solid], k=samples)
    prepared = [(t[0], sub(t[1], t[0]), sub(t[2], t[0]), n) for t, n in zip(tris, normals)]
    found = []
    for i in picks:
        r1, r2 = math.sqrt(rnd.random()), rnd.random()
        wa, wb, wc = 1 - r1, r1 * (1 - r2), r1 * r2
        a, b, c = tris[i]
        o = tuple(wa * a[k] + wb * b[k] + wc * c[k] for k in range(3))
        d = tuple(-x for x in normals[i])
        best = None
        for j, (p, e1, e2, n) in enumerate(prepared):
            # only faces that look away from the ray can be the opposite side of a wall
            if j == i or dot(n, d) < 0.2:
                continue
            h = cross(d, e2)
            det = dot(e1, h)
            if abs(det) < 1e-12:
                continue
            s = sub(o, p)
            u = dot(s, h) / det
            if u < -1e-9 or u > 1 + 1e-9:
                continue
            q = cross(s, e1)
            v = dot(d, q) / det
            if v < -1e-9 or u + v > 1 + 1e-9:
                continue
            dist = dot(e2, q) / det
            if dist > 1e-6 and (best is None or dist < best):
                best = dist
        if best is not None:
            found.append((best, o))
    return sorted(found)


def check(path, unit="mm", bed=(250, 250, 250), min_wall=1.2, samples=None, angle=45.0):
    k = UNITS[unit]
    tris = [tuple(tuple(c * k for c in p) for p in t) for t in read_stl(path)]
    if any(not math.isfinite(c) for t in tris for p in t for c in p):
        raise ValueError("the file has coordinates that are not numbers")
    lo = [min(p[a] for t in tris for p in t) for a in range(3)]
    hi = [max(p[a] for t in tris for p in t) for a in range(3)]
    dims = [hi[a] - lo[a] for a in range(3)]
    size = max(dims)
    if size <= 0:
        raise ValueError("the model has no size")

    open_edges, multiple, flipped, shells, dropped = topology(tris, size)
    volume = sum(dot(a, cross(b, c)) for a, b, c in tris) / 6
    inside_out = volume < 0 and not open_edges
    if inside_out:
        tris = [t[::-1] for t in tris]

    normals, areas, overhang, contact = [], [], 0.0, 0.0
    layer = max(0.05, size * 1e-4)
    limit = -math.cos(math.radians(angle))
    for a, b, c in tris:
        n = cross(sub(b, a), sub(c, a))
        length = math.sqrt(dot(n, n))
        area = length / 2
        unit_n = (n[0] / length, n[1] / length, n[2] / length) if length else (0.0, 0.0, 0.0)
        normals.append(unit_n)
        areas.append(area)
        if unit_n[2] < limit - 1e-6:
            if max(a[2], b[2], c[2]) <= lo[2] + layer:
                contact += area
            else:
                overhang += area

    if samples is None:
        samples = max(60, min(600, 4_000_000 // max(1, len(tris))))
    walls = thinnest(tris, normals, areas, samples) if len(tris) <= 200_000 else []
    thin = [w for w in walls if w[0] < min_wall - 1e-3]

    errors, warnings = [], []
    if open_edges:
        errors.append(f"{open_edges} open edges: the surface has holes, so the inside is not defined")
    if multiple:
        errors.append(f"{multiple} edges shared by more than two faces: solids touch along an edge or a face")
    if flipped:
        errors.append(f"{flipped} edges between faces with opposite orientation: some normals are flipped")
    if inside_out:
        errors.append("the model is inside out: every normal points to the inside")
    if sorted(dims)[0] <= 0:
        errors.append("the model is flat: one dimension is zero")
    if any(d > b + 1e-6 for d, b in zip(sorted(dims), sorted(bed))):
        errors.append("it does not fit in the printer, even with the axes swapped: scale it or split it")
    elif any(d > b + 1e-6 for d, b in zip(dims, bed)):
        warnings.append("it fits only if it is turned")
    if size < 5 or size > 1000:
        warnings.append(f"the longest side is {size:.4g} mm: check the unit, STL files do not store it")
    if shells > 1:
        warnings.append(f"{shells} separate shells: loose parts, solids that were not joined or a closed cavity")
    # one short ray next to an edge or a corner is not a thin wall
    if len(thin) >= max(2, 0.01 * len(walls)):
        warnings.append(f"walls under {min_wall:g} mm in {100 * len(thin) / len(walls):.0f}% of the sampled surface, down to {thin[0][0]:.2f} mm")
    if contact < 0.02 * dims[0] * dims[1]:
        warnings.append(f"only {contact:.1f} mm2 rest on the bed: turn the model, or expect supports under it")
    if overhang > 0.02 * sum(areas):
        warnings.append(f"{overhang:.0f} mm2 of overhangs steeper than {angle:g} degrees: they need supports, a chamfer or another orientation")
    if len(tris) > 200_000:
        warnings.append("wall thickness was not measured: the file has more than 200,000 triangles")

    return {
        "file": path, "unit": unit, "triangles": len(tris), "degenerate_triangles": dropped,
        "size_mm": [round(d, 3) for d in dims], "volume_cm3": round(abs(volume) / 1000, 3),
        "surface_cm2": round(sum(areas) / 100, 2), "bed_contact_mm2": round(contact, 1),
        "overhang_mm2": round(overhang, 1), "shells": shells, "open_edges": open_edges,
        "thinnest_wall_mm": round(walls[0][0], 3) if walls else None,
        "thinnest_wall_at": [round(c, 2) for c in walls[0][1]] if walls else None,
        "samples": len(walls), "errors": errors, "warnings": warnings, "ok": not errors,
    }


def main():
    p = argparse.ArgumentParser(description="Check an STL file before 3D printing it.")
    p.add_argument("file")
    p.add_argument("--unit", choices=sorted(UNITS), default="mm", help="unit of the file (default: mm)")
    p.add_argument("--bed", nargs=3, type=float, default=[250, 250, 250], metavar=("X", "Y", "Z"), help="printer volume in mm (default: 250 250 250)")
    p.add_argument("--min-wall", type=float, default=1.2, help="minimum wall in mm (default: 1.2)")
    p.add_argument("--angle", type=float, default=45.0, help="overhang limit in degrees from vertical (default: 45)")
    p.add_argument("--samples", type=int, help="points to measure wall thickness (default: by file size)")
    p.add_argument("--json", action="store_true", help="print the report as JSON")
    o = p.parse_args()
    try:
        r = check(o.file, o.unit, o.bed, o.min_wall, o.samples, o.angle)
    except (OSError, ValueError, struct.error) as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    if o.json:
        print(json.dumps(r, indent=2))
    else:
        print("size       " + " x ".join(f"{d:g}" for d in r["size_mm"]) + " mm")
        print(f"volume     {r['volume_cm3']:g} cm3 (solid)")
        print(f"triangles  {r['triangles']}, shells {r['shells']}")
        print(f"bed        {r['bed_contact_mm2']:g} mm2 of contact, {r['overhang_mm2']:g} mm2 of overhangs")
        if r["thinnest_wall_mm"] is not None:
            print(f"wall       {r['thinnest_wall_mm']:g} mm the shortest sample, at {tuple(r['thinnest_wall_at'])}, of {r['samples']}")
        for e in r["errors"]:
            print(f"ERROR      {e}")
        for w in r["warnings"]:
            print(f"WARNING    {w}")
        print("RESULT     " + ("no errors" if r["ok"] else "errors to fix") + (f", {len(r['warnings'])} warnings" if r["warnings"] else ""))
    return 0 if r["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
