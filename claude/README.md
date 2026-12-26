# Makio · Impresión 3D en Chile

Versión del plugin para el directorio de Claude. Reúne el conector de Makio (`https://makio.cl/mcp`) y la skill `imprimir-3d`, para cotizar, diseñar y pedir piezas impresas en 3D con despacho a las 346 comunas de Chile. No requiere cuenta ni clave.

*3D printing service in Chile. Quote STL, 3MF, OBJ and STEP files, design parts from their measurements and prepare an order. Prices in CLP, delivery only in Chile. Tool responses are in Spanish.*

## Qué se puede pedir

- «Cotiza `soporte.stl` en PETG con despacho a Valdivia.»
- «Diseña un gancho de pared de 50 mm con dos perforaciones para tornillo M4.»
- «Haz un relieve del Volcán Osorno de 12 cm.»
- «Haz una medalla de 60 mm con este logo.»

## Qué envía

El archivo 3D o los pasos del diseño, las opciones de impresión y la comuna, a makio.cl, por el conector. Para una pieza con logo, la forma del logo. Para una litofanía, la foto reducida a 180 puntos en grises, que se guarda para poder cambiar la medida. Los modelos se guardan con un identificador aleatorio y los ve quien tenga el enlace: no conviene subir diseños confidenciales. No se envían la conversación, contraseñas ni datos de pago.

Ninguna herramienta cobra ni crea pedidos. La persona revisa y paga en makio.cl.

- Documentación: https://makio.cl/desarrolladores/mcp
- Privacidad: https://makio.cl/legal/privacidad
- Condiciones: https://makio.cl/legal/terminos
- Ayuda: hola@makio.cl
