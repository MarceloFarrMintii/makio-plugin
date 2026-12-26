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

**GitHub Copilot CLI**

```
copilot plugin install MarceloFarrMintii/makio-plugin
```

**Sólo la skill**

```
npx skills add MarceloFarrMintii/makio-plugin
```

**Claude, ChatGPT y otros clientes MCP**: agregar un conector con la dirección `https://makio.cl/mcp`. Instrucciones en https://makio.cl/conectar

## Skills

| Skill | Función | Requiere |
|---|---|---|
| `check-3d-print` | Revisa un STL antes de imprimirlo: medidas, paredes delgadas, agujeros en la malla, partes sueltas y voladizos. Sirve con cualquier impresora | Python 3.9 o superior. Funciona sin internet y no envía el archivo |
| `imprimir-3d` | Cotiza, genera y pide piezas en Makio | Internet |

## Herramientas

| Herramienta | Función |
|---|---|
| `cotizar_impresion_3d` | Mide un STL, 3MF, OBJ o STEP y entrega el precio |
| `subir_modelo_3d`, `enviar_modelo_3d` | Entregan la tarjeta y el enlace donde la persona sube su archivo |
| `disenar_pieza_3d` | Construye un sólido a partir de medidas |
| `personalizar_pieza_de_galeria` | Configura uno de 94 modelos |
| `crear_pieza_con_logo` | Enlace para una medalla, llavero, galvano, logo de sobremesa o sello a partir de un PNG, JPG o SVG |
| `crear_logo_para_pared` | Enlace para un logo de 25 a 60 cm que se pega al muro, con un color por zona |
| `crear_litofania` | Enlace para una placa en relieve que muestra una foto a contraluz |
| `relieve_de_chile` | Genera el relieve de cualquier lugar del país. Con una ruta GPX, entrega el enlace para subirla |
| `materiales_y_precios` | Tarifas, colores, plazos y talleres |
| `preparar_compra` | Devuelve el total y el enlace donde la persona paga |
| `estado_pedido` | Informa la etapa del pedido |

Ninguna herramienta cobra. La persona revisa y paga en la página de Makio.

## In English

**`check-3d-print`.** Guides the design of a part for FDM printing and checks the exported STL with an offline script: size, wall thickness, open and non-manifold edges, flipped normals, loose shells, overhangs and bed contact. Python 3.9 standard library only. It works with any printer, sends nothing and does not use Makio.

**`imprimir-3d` and the MCP server.** They let an agent measure an STL, 3MF, OBJ or STEP file, build a solid from a list of steps in millimeters, check it for 3D printing (thin walls, loose parts, size) and return its weight, print time and price.

**Requirements.** Internet access. No account, API key or local install. `imprimir-3d` uses `curl` to upload 3D files of up to 4 MB and logos. Without a terminal, the person uploads them on the website.

**What it sends.** The 3D file or the design steps, the options and the comuna, to https://makio.cl. For a logo part, the image if it is sent from the terminal, or its outline if the person uploads it on the website: the image is not stored. For a lithophane, the crop in grayscale. For a GPX route, a simplified track. Uploaded models are stored under a random id: anyone with the link can see them. Do not upload confidential designs.

**Privacy.** https://makio.cl/legal/privacidad

**Support.** hola@makio.cl

**Limits.** Manufacture and delivery are only available in Chile, with prices in CLP. Measuring, designing and downloading the STL work from any country. Tool responses are in Spanish. One part measures up to 250 × 250 × 250 mm. No tool charges or places orders: the person reviews and pays on the website.

**Documentation.** Tools, inputs, outputs, side effects, errors and limits: https://makio.cl/desarrolladores/mcp

**Files.** `plugin.json`, `mcp.json` and `skills/` follow the Agent Plugins 1.0.0 specification. `.claude-plugin/` and `.mcp.json` are for Claude Code, `claude/` is the version for the Claude directory, without scripts, `.cursor-plugin/` for Cursor and Grok Bot, and `gemini-extension.json` for Gemini CLI.
