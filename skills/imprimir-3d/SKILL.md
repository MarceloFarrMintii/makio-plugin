---
name: imprimir-3d
description: Cotiza, genera y pide impresiones 3D con despacho en Chile. Usar cuando la persona quiere fabricar una pieza en Chile, saber cuánto cuesta imprimir un archivo STL, 3MF, OBJ o STEP, obtener un repuesto, un objeto con nombre o texto, letras para un local, una medalla, llavero, galvano o sello con un logo, una foto en relieve que se ve a contraluz (litofanía), o el relieve de un cerro.
---

# Imprimir en 3D en Chile con Makio

## Elegir la herramienta

| Caso | Herramienta |
|---|---|
| Un archivo en el disco, con internet | Subirlo con `curl` (abajo) |
| Un archivo que tiene la persona, o en un entorno sin internet | `subir_modelo_3d`: la persona lo sube en la tarjeta o en la página |
| Un archivo publicado en una dirección https | `cotizar_impresion_3d`, con `url` |
| Una idea simple: caja, soporte, placa, llavero | `disenar_pieza_3d` |
| Llaveros, letras volumétricas, trofeos, lámparas, floreros, relojes, ajedrez | `personalizar_pieza_de_galeria`; para una serie con textos distintos, `textos` |
| Una medalla, llavero, galvano, logo de sobremesa o sello con un logo en PNG, JPG o SVG | `crear_pieza_con_logo` (abajo) |
| Un logo de 25 a 60 cm para pegar al muro, con un color por zona | `crear_logo_para_pared` (abajo) |
| Una foto en relieve que se ve a contraluz, como placa, placa curva o llavero | `crear_litofania` (abajo) |
| Un cerro, volcán, isla o ciudad | `relieve_de_chile`; con `paneles` 2 o 3 genera un mural de hasta 72 cm |
| Un relieve con una ruta de trekking o bicicleta | `relieve_de_chile` con `ruta: true`: entrega un enlace donde la persona sube su archivo GPX. No pedir ni copiar coordenadas |
| Una forma orgánica o compleja | Modelarla con OpenSCAD, CadQuery, Blender o Claude 3D Builds y subir el STL |

## Subir un archivo local

Hasta 4 MB:

```bash
curl -sS --data-binary @pieza.stl "https://makio.cl/api/v1/modelos?nombre=pieza.stl&origen=claude-code"
```

La respuesta incluye `modelo.id`, el precio y `enlaces.comprar`. Para archivos más grandes, de hasta 60 MB, `subir_modelo_3d` entrega el enlace donde la persona los sube. Un STL no guarda su unidad: si la medida sale rara, agrega `&unidad=cm` o `&unidad=pulgadas`.

## Crear una pieza con un logo

1. Preguntar a la persona si tiene autorización para usar el logo. Informar que el dibujo queda en relieve, en un solo color.
2. Con el logo en PNG o JPG y una terminal con internet:

```bash
curl -sS -F imagen=@logo.png -F producto=medalla -F tam=60 -F cantidad=20 -F autoriza=si -F origen=claude-code https://makio.cl/api/v1/insignia
```

   `producto` y `tam`, el lado mayor en mm: `medalla` 45 a 100, `llavero` 30 a 80, `galvano` 100 a 200, `logo` 100 a 230, `sello` 20 a 80. También acepta `texto`, `base`, `material`, `color` y `comuna`. `autoriza=si` declara lo que respondió la persona.
3. Mirar la foto de `logo.foto`: el relieve debe mostrar el dibujo. Si se levantó el fondo o falta una zona, repetir con otro `umbral`, de 3 a 97, o con `invertir=true`.

Con un SVG, o sin terminal, `crear_pieza_con_logo` entrega un enlace con la pieza y la medida elegidas, donde la persona sube la imagen y ve el precio.

## Crear un logo para pared

Con la misma autorización, `crear_logo_para_pared` entrega un enlace con el lado mayor (`tam`, 250 a 600 mm), el espesor y el material elegidos. Ahí la persona sube la imagen, corrige los colores de cada zona y ve las partes, el precio y la plantilla de montaje.

PLA sólo en interior y lejos del sol; para exterior, ASA. Cada zona usa el plástico más parecido, no el tono exacto de la marca. No incluye luz, adhesivo ni instalación.

## Crear una litofanía

1. Preguntar a la persona si la foto es suya o tiene permiso para usarla, y si están de acuerdo quienes aparecen.
2. `crear_litofania` entrega un enlace con el formato, la proporción y la medida elegidos. Ahí la persona sube la foto, elige el encuadre y ve la pieza a contraluz y su precio.

Informar que la vista a contraluz es una simulación y que se vende sólo la pieza, sin luz ni partes eléctricas. La foto se procesa en el navegador de la persona.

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
