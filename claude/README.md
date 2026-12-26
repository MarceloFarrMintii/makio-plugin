# Makio · Impresión 3D en Chile

Versión del plugin para el directorio de Claude. Reúne el conector de Makio y la guía `imprimir-3d`, para cotizar, diseñar y pedir piezas impresas en 3D con despacho a las 346 comunas de Chile. No requiere cuenta.

*3D printing service in Chile. Quote STL, 3MF, OBJ and STEP files, design parts from their measurements and prepare an order. Prices in CLP, delivery only in Chile. Tool responses are in Spanish. This plugin runs no code: it is a text guide and a connector. The person uploads files, logos and photos on makio.cl.*

## Qué se puede pedir

- «Cotiza `soporte.stl` en PETG con despacho a Valdivia.»
- «Diseña un gancho de pared de 50 mm con dos perforaciones para tornillo M4.»
- «Haz un relieve del Volcán Osorno de 12 cm.»
- «Quiero 25 llaveros de 45 mm con el logo de mi empresa.» Claude entrega un enlace a makio.cl, donde la persona sube la imagen.
- «Quiero una foto en relieve de 10 cm para ver a contraluz.» También con un enlace.

## Qué ejecuta

Nada. El plugin tiene dos partes: una guía en texto, llamada `imprimir-3d`, y la dirección del conector de Makio. No incluye programas, y no descarga ni instala nada.

El conector de Makio también atiende a otros asistentes, y algunas de sus respuestas llevan código para ellos: las que reciben un archivo 3D, un logo o una foto. Este plugin no usa ese código. La guía indica a Claude que no lo ejecute. Los archivos, los logos y las fotos los sube la persona.

## Qué envía

- **Por el conector, a makio.cl:** los pasos del diseño o la configuración elegida, las opciones de impresión y la comuna. Si la persona arrastra un archivo a la tarjeta, también ese archivo.
- **En la página makio.cl:** el archivo o la imagen que la persona decide subir. La imagen de un logo y la foto de una litofanía se procesan en su navegador. Para crear la pieza, Makio recibe el contorno del logo o el recorte en grises de la foto, crea el modelo 3D y no guarda la imagen.

Los modelos se guardan con un identificador aleatorio y los ve quien tenga el enlace: no conviene subir diseños confidenciales. El modelo de una litofanía muestra la foto en relieve. No se envían la conversación ni datos de pago.

Ninguna herramienta cobra ni crea pedidos. La persona revisa y paga en makio.cl.

- [Documentación](https://makio.cl/desarrolladores/mcp)
- [Privacidad](https://makio.cl/legal/privacidad)
- [Condiciones](https://makio.cl/legal/terminos)
- Ayuda: hola@makio.cl
