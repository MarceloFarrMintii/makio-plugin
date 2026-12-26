# Makio · Impresión 3D en Chile

Plugin y skill para cotizar, generar y pedir impresiones 3D desde un asistente de IA. Despacho a las 346 comunas de Chile. No requiere cuenta ni clave.

*3D printing service in Chile. Quote, design and order parts from any MCP client. Prices in Chilean pesos. Parts are made and delivered in Chile only.*

- Sitio: https://makio.cl
- Servidor MCP: `https://makio.cl/mcp` (Streamable HTTP, sin autenticación)
- API: https://makio.cl/desarrolladores
- Introducción para asistentes: https://makio.cl/empezar.txt

## Instalar

**Claude Code**

```
/plugin marketplace add MarceloFarrMintii/makio-plugin
/plugin install makio@makio
```

**Gemini CLI**

```
gemini extensions install https://github.com/MarceloFarrMintii/makio-plugin
```

**Grok Bot**

Hay seis plantillas de Bot, con instrucciones en español e inglés: https://makio.cl/conectar/grok-bot. El manifiesto del plugin para Grok Bot y Cursor está en `.cursor-plugin/plugin.json`.

**Sólo la skill**

```
npx skills add MarceloFarrMintii/makio-plugin
```

**Claude, ChatGPT y otros clientes MCP**: agregar un conector con la dirección `https://makio.cl/mcp`. Instrucciones en https://makio.cl/conectar

## Herramientas

| Herramienta | Función |
|---|---|
| `cotizar_impresion_3d` | Mide un STL, 3MF, OBJ o STEP y entrega el precio |
| `subir_modelo_3d`, `enviar_modelo_3d` | Reciben el archivo de la persona o del asistente |
| `disenar_pieza_3d` | Construye un sólido a partir de medidas |
| `personalizar_pieza_de_galeria` | Configura uno de 94 modelos |
| `crear_pieza_con_logo` | Medalla, llavero, galvano, logo de sobremesa o sello a partir de un PNG, JPG o SVG |
| `relieve_de_chile` | Genera el relieve de cualquier lugar del país |
| `materiales_y_precios` | Tarifas, colores, plazos y talleres |
| `preparar_compra` | Devuelve el total y el enlace donde la persona paga |
| `estado_pedido` | Informa la etapa del pedido |

Ninguna herramienta cobra. La persona revisa y paga en la página de Makio.
