---
name: imprimir-3d
description: Cotiza, genera y pide impresiones 3D con despacho en Chile. Usar cuando la persona quiere fabricar una pieza en Chile, saber cuánto cuesta imprimir un archivo STL, 3MF, OBJ o STEP, obtener un repuesto, un objeto con nombre o texto, letras para un local o el relieve de un cerro.
---

# Imprimir en 3D en Chile con Makio

## Elegir la herramienta

| Caso | Herramienta |
|---|---|
| Un archivo en el disco, con internet | Subirlo con `curl` (abajo) |
| Un archivo en un entorno sin internet, como el de Claude en la web | `enviar_modelo_3d` (abajo) |
| Una idea simple: caja, soporte, placa, llavero | `disenar_pieza_3d` |
| Llaveros, letras volumétricas, trofeos, lámparas, floreros, relojes, ajedrez | `personalizar_pieza_de_galeria`; para una serie con textos distintos, `textos` |
| Un cerro, volcán, isla o ciudad | `relieve_de_chile`; con `paneles` 2 o 3 genera un mural de hasta 72 cm |
| Una forma orgánica o compleja | Modelarla con OpenSCAD, CadQuery, Blender o Claude 3D Builds y subir el STL |

## Subir un archivo local

Hasta 4 MB:

```bash
curl -sS --data-binary @pieza.stl "https://makio.cl/api/v1/modelos?nombre=pieza.stl&origen=claude-code"
```

La respuesta incluye `modelo.id`, el precio y `enlaces.comprar`. Para archivos más grandes, `subir_modelo_3d` entrega una URL firmada y los comandos. Un STL no guarda su unidad: si la medida sale rara, agrega `&unidad=cm` o `&unidad=pulgadas`.

## Enviar un archivo sin internet

Si el entorno de código no tiene salida a la red, no hay que pedirle a la persona que suba el archivo. `enviar_modelo_3d` llamada sin líneas entrega un script de Python que convierte el archivo en líneas de texto. Se ejecuta y las líneas se copian, sin cambios, en la misma herramienta. La respuesta indica si falta alguna. Con archivos muy detallados, como relieves o figuras escaneadas, conviene la tarjeta de `subir_modelo_3d`.

## Taller específico

Makio asigna el taller sin costo. Si la persona nombra uno (por ejemplo, Rabbit Hole), se agrega `taller` en la cotización y en `preparar_compra`. `materiales_y_precios` lista los identificadores. Informar antes de entregar el enlace: el precio con ese taller, que es mayor y cerrado; el precio con uno asignado por Makio; la confirmación posterior al pago; y que Makio es independiente de ese taller.

## Diseñar para que se pueda imprimir

- Paredes de 1,2 mm o más. Para piezas que cargan peso, 2,4 mm y resistencia `fuerte`.
- Holgura de 0,2 a 0,3 mm por lado entre piezas que encajan.
- Hoyos para tornillos: M3 a 3,4 mm, M4 a 4,5 mm, M5 a 5,5 mm.
- Voladizos de más de 45° necesitan soporte, que cuesta más y deja marca. Un chaflán los evita.
- Apoyar la cara plana más grande en Z = 0. Las capas se separan con más facilidad en vertical: acostar los ganchos.
- Texto en relieve: trazo de 1 mm o más, y 6 mm de alto como mínimo.
- Máximo 250 mm por lado y por parte.

## Material según uso

- **PLA**: uso interior, regalos, maquetas. Hasta 55 °C: se deforma dentro de un auto al sol.
- **PETG**: contacto con agua, carcasas, repuestos. Hasta 75 °C.
- **ASA**: exterior, autos, sol directo. Hasta 95 °C.
- **TPU**: fundas, patas antideslizantes, juntas.
- **Resina**: miniaturas y detalle fino. Es más frágil.

## Antes de entregar el enlace de compra

1. Revisar la imagen que devuelve la herramienta: que la forma sea la pedida.
2. Leer los avisos (paredes delgadas, partes sueltas, tamaño) y corregir el diseño si corresponde.
3. Informar precio, material, medidas y plazo. El precio es definitivo e incluye IVA; sólo se agrega el despacho.
4. Si el total no alcanza el pedido mínimo, informarlo: se puede completar con más unidades u otras piezas.

`preparar_compra` reúne varias piezas en un carro. La persona revisa y paga en la página: ninguna herramienta cobra.
