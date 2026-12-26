---
name: imprimir-3d
description: Cotiza, genera y pide impresiones 3D con despacho en Chile. Usar cuando la persona quiere fabricar una pieza en Chile, saber cuánto cuesta imprimir un archivo STL, 3MF, OBJ o STEP, obtener un repuesto, un objeto con nombre o texto, letras para un local, una medalla, llavero, galvano o sello con un logo, o el relieve de un cerro.
---

# Imprimir en 3D en Chile con Makio

## Elegir la herramienta

| Caso | Herramienta |
|---|---|
| Un archivo en el disco, con internet | Subirlo con `curl` (abajo) |
| Un archivo en un entorno sin internet, como el de Claude en la web | `enviar_modelo_3d` (abajo) |
| Una idea simple: caja, soporte, placa, llavero | `disenar_pieza_3d` |
| Llaveros, letras volumétricas, trofeos, lámparas, floreros, relojes, ajedrez | `personalizar_pieza_de_galeria`; para una serie con textos distintos, `textos` |
| Una medalla, llavero, galvano, logo de sobremesa o sello con un logo en PNG, JPG o SVG | `crear_pieza_con_logo` (abajo) |
| Un cerro, volcán, isla o ciudad | `relieve_de_chile`; con `paneles` 2 o 3 genera un mural de hasta 72 cm |
| Una forma orgánica o compleja | Modelarla con OpenSCAD, CadQuery, Blender o Claude 3D Builds y subir el STL |

## Subir un archivo local

Hasta 4 MB:

```bash
curl -sS --data-binary @pieza.stl "https://makio.cl/api/v1/modelos?nombre=pieza.stl&origen=claude-code"
```

La respuesta incluye `modelo.id`, el precio y `enlaces.comprar`. Para archivos más grandes, `subir_modelo_3d` entrega una URL firmada y los comandos. Un STL no guarda su unidad: si la medida sale rara, agrega `&unidad=cm` o `&unidad=pulgadas`.

## Enviar un archivo sin internet

`enviar_modelo_3d` llamada sin líneas entrega un script de Python que convierte el archivo en líneas de texto. Ejecutarlo y copiar las líneas, sin cambios, en la misma herramienta. La respuesta indica si falta alguna. No pedir a la persona que suba el archivo. Con archivos muy detallados, como relieves o figuras escaneadas, conviene la tarjeta de `subir_modelo_3d`.

## Crear una pieza con un logo

1. Preguntar a la persona si tiene autorización para usar el logo. Sin su respuesta, la herramienta no crea la pieza.
2. `crear_pieza_con_logo` llamada sin líneas entrega un script de Python que reduce la imagen a unas 30 a 80 líneas de texto. Ejecutarlo y copiar las líneas, sin cambios, en la misma herramienta, con la pieza, la medida y el texto.
3. Revisar en la imagen que el relieve muestre el dibujo. Si se levantó el fondo o falta una zona, repetir con el código de carga y otro `umbral` o `invertir`, sin volver a enviar las líneas.

Sin un entorno de código, la primera llamada entrega también un enlace a la página con la pieza y las medidas elegidas, donde la persona sube la imagen.

## Taller específico

Makio asigna el taller sin costo. Si la persona nombra uno (por ejemplo, Rabbit Hole), se agrega `taller` en la cotización y en `preparar_compra`. `materiales_y_precios` lista los identificadores. Informar antes de entregar el enlace: el precio con ese taller, que es mayor; el precio con uno asignado por Makio; la confirmación posterior al pago; y que Makio es independiente de ese taller.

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
3. Informar precio, material, medidas y plazo. El despacho se suma según la comuna.
4. Si el total no alcanza el pedido mínimo, informarlo: se puede completar con más unidades u otras piezas.

`preparar_compra` reúne varias piezas en un carro. La persona revisa y paga en la página: ninguna herramienta cobra.
