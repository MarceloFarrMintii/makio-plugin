---
name: check-3d-print
description: 'Design a part for FDM 3D printing and check the STL before printing it. Use when the user asks for a printable part, writes OpenSCAD, CadQuery, build123d or Blender code for 3D printing, exports an STL, or asks whether a model will print. Includes an offline script that measures size, wall thickness, holes in the mesh, loose parts and overhangs.'
license: MIT
---

# Check a part before 3D printing

A model that renders well can still fail in the printer: a wall thinner than the nozzle can fill, a hole in the mesh, a solid that touches another without being joined, or the wrong unit. This skill measures the exported file instead of trusting the preview.

It works offline with Python 3.9 or later. It does not need an account, and the script does not send or write any file.

## Steps

1. **Ask for what cannot be guessed:** the measurements that must fit another object, the load, the temperature and whether it is used outdoors. If the user has the object, ask for a caliper measurement of it instead of a catalog value.
2. **Write the model with named parameters** in millimeters, with the clearance as its own parameter. Join the solids with a small overlap (0.01 mm or more): faces that only touch leave a non-manifold edge.
3. **Export the STL and check it.** `scripts/check_stl.py` is in the folder of this skill.

   ```bash
   python3 scripts/check_stl.py part.stl --bed 220 220 250 --min-wall 1.2
   ```

   Use the bed of the user's printer. `--unit cm` or `--unit in` converts a file in another unit, and `--json` prints the report as data. Exit code 1 means there are errors.
4. **Correct the source, not the mesh.** Use the table below, export again and repeat until there are no errors.
5. **Explain every warning that stays.** Some are intended, for example two shells in a hinge printed in place.
6. **Report the measured values:** size, thinnest wall and where it is, orientation, supports and the clearance used. Say that a fit is confirmed only with a printed test piece.

## What each result means

| Result | Usual cause | Correction |
|---|---|---|
| Open edges | A missing face, or a surface that was not closed | Close the profile before the extrusion. In a mesh editor, fill the hole |
| Edges shared by more than two faces | Two solids that touch along an edge | Overlap them by 0.01 mm or separate them by the clearance |
| Opposite orientation, inside out | A negative scale, or a polyhedron with faces in the wrong order | Reverse the order of the vertices. Avoid negative scales |
| Separate shells | A missing union, floating text, a closed cavity or parts meant to be apart | Join them, delete the leftover, or confirm that it is intended |
| Thin walls | Text strokes, cones and tangent holes | Thicken the wall, or lower `--min-wall` only if the nozzle is smaller |
| Overhangs | Horizontal ledges and the top of large holes | Turn the part, add a 45° chamfer or use a teardrop hole |
| Little contact with the bed | A rounded base, or a part standing on an edge | Turn it, or cut a flat of a few millimeters |
| Longest side under 5 mm or over 1000 mm | The file is in inches, centimeters or meters | Run it again with `--unit` and compare with a known measurement |

## Starting values for a 0.4 mm nozzle

They are starting points. Printer, material and orientation change them, so print a test piece before a large part.

| Feature | Value |
|---|---|
| Wall | 1.2 mm (three lines). 2.4 mm in a part that carries load |
| Clearance per side | 0.2 to 0.3 mm to assemble by hand. 0.4 mm for a hinge printed in place |
| Screw holes | M3: 3.4 mm. M4: 4.5 mm. M5: 5.5 mm |
| Raised text | Strokes of 1 mm, letters of 6 mm or more |
| Overhang without support | Up to 45° from vertical |
| Load | Layers separate more easily than they break: lay hooks and clips flat so that the force runs along the layers |

| Material | Use | Limit |
|---|---|---|
| PLA | Indoor parts, models, jigs | Softens near 55 °C: not for a car in the sun |
| PETG | Water, housings, spare parts | About 75 °C |
| ASA | Outdoors, sun, cars | About 95 °C. Needs an enclosed printer |
| TPU | Covers, feet, gaskets | Flexible: it does not hold a precise size |

## What the script does not detect

- Faces that cross each other inside the part. Join the solids in the source, and look at the layers in the slicer.
- Every thin spot. It samples 60 to 600 points: raise `--samples` for text and small details. The shortest sample can also be next to a sharp edge, where the part is not thin, so look at its position.
- Long bridges, strength, warping, or whether the part fits its counterpart.

Do not tell the user that a part is ready only because the script passes. Say what was measured and what was not.
