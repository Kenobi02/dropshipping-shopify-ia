# Kit Manager de Dropshipping con IA (Shopify)

Claude como **manager de tu tienda**. Primero la monta contigo: te hace unas preguntas sobre tu negocio, te ayuda a crear la tienda si aún no la tienes, crea tus mercados y deja los productos listos (textos en español, precios con envío incluido, colecciones e imágenes). Después te asiste a diario con **descuentos y promociones, clientes y pedidos**.

No publica tus productos por ti: quedan en borrador y los publicas tú. Crea los mercados que elijas (el principal queda activo si tu tienda no tenía ninguno; el resto en borrador).

## Cómo se usa (3 pasos)
1. Descarga el ZIP (en GitHub: botón verde **Code → Download ZIP**), descomprímelo y **abre la carpeta en VS Code** con la extensión Claude Code. La carpeta puede llamarse `dropshipping-shopify-ia-main`; no importa.
2. Escribe **`/setup`**. Comprueba tu equipo, te pide conectar Shopify si falta, te hace el cuestionario de tu negocio y guarda el contexto. Solo la primera vez, y no toca tu tienda.
3. Escribe **`Prepara mi tienda`**. Empieza la preparación. Después, para el día a día, háblale: "¿qué pedidos tengo pendientes?", "crea un código de 10 %", "añade México como mercado".

Más detalle paso a paso en [`EMPIEZA-AQUI.md`](EMPIEZA-AQUI.md).

## Qué necesitas
1. **VS Code + la extensión Claude Code** y tu cuenta de Claude. En Windows, también Git para Windows.
2. El **conector de Shopify** en Claude (obligatorio). **El kit no lo instala por ti**: si no lo tienes, `/setup` te lo pedirá y te dirá cómo conectarlo; lo activas y autorizas tú con tu cuenta.
3. Una cuenta de **DSers** (el plan gratuito sirve para empezar) conectada a tu tienda, para importar productos.
4. Opcional: el **conector de Higgsfield** para mejorar imágenes con IA (es de pago; sin él, las imágenes se quedan como vienen del proveedor).
5. Opcional: **Python**, solo para la calculadora de precios. Sin él, Claude calcula con la misma fórmula.

## Qué hace
**`/setup` te pregunta:**
- Si ya tienes tienda en Shopify. Si no, o no sabes cómo, te ayuda a crearla (nombre, nicho, estilo).
- En qué mercados quieres vender (Estados Unidos, Canadá, México, República Dominicana u otros), en qué moneda, cuánto envío estimar y cuánto quieres ganar como mínimo por venta.

**Después, cuando le hables, puede:**
- **Mercados:** crear y editar mercados, la moneda, y activarlos o pausarlos cuando tú lo pidas.
- **Descuentos y promociones:** crear códigos o descuentos automáticos, envío gratis, «compra X lleva Y», por producto, colección o mercado. Calcula antes que no vendas con pérdida.
- **Clientes:** responder preguntas (cuántos, de dónde, quién repite, quién nunca compró).
- **Pedidos:** ver lo pendiente de enviar, el estado de un pedido, redactar la respuesta a un cliente y calcular ventas.
- **Productos:** textos, precios, colecciones e imágenes de lo que importes con DSers.

## Antes de usarla
- **Revisa el envío de cada producto en DSers.** El kit pone precios que absorben **15 USD de envío** por defecto. Si el envío real es otro, dile a Claude para que recalcule y no vendas por debajo del costo.
- **La pasarela de pago, los impuestos y las tarifas de envío no se tocan por su cuenta.** Dependen de tu país y de tus datos; configúralos tú en Shopify. Si tienes dudas con las tarifas de un país, pídele ayuda a Claude en el chat.
- **Los productos quedan en borrador.** Revísalos y publica tú. Revisa también las tarifas de envío de cada mercado antes de activar más.
- **Reembolsos, cancelaciones y cambios de dinero** solo los hace si se lo pides de forma explícita para ese pedido.
- **Datos de tus clientes:** el kit muestra lo mínimo y no los guarda en archivos. Si grabas la pantalla, ten cuidado con nombres y correos.
- **Si Claude no puede leer tus clientes o pedidos**, casi siempre es una configuración de seguridad de tu cuenta o de la conexión de Shopify. Pregúntale a Claude y te guiará para revisar los permisos.

## Contenido
```
├── EMPIEZA-AQUI.md · README.md · CLAUDE.md
├── .claude/
│   ├── settings.json
│   ├── commands/  setup.md · tienda.md
│   └── skills/dropshipping-shopify-ia/
│       ├── SKILL.md
│       ├── scripts/precios.py
│       └── references/  cuestionario · mercados · descuentos · clientes · pedidos ·
│                        precios · reglas-textos · auditoria · imagenes · recetas-shopify · dsers
└── workspace/   (aquí se guardan tus respuestas del /setup; no se sube a GitHub)
```
- `scripts/precios.py`: calculadora de precios y de descuentos. Ejemplo: `python .claude/skills/dropshipping-shopify-ia/scripts/precios.py --costo 4.25 --envio 15`; con `--precio 34.99 --descuento 20` ves qué descuento aguanta un producto.

## ¿Prefieres usarla como skill suelta?
La carpeta `.claude/skills/dropshipping-shopify-ia/` es una skill completa. Si la subes a la app de Claude como skill (el menú puede variar según tu versión), funciona igual, pero sin el comando `/setup`: la propia skill te hace el cuestionario la primera vez.

## Licencia
MIT: puedes usar, copiar y modificar el kit libremente. Ver [`LICENSE`](LICENSE).

## Aviso
Los precios y márgenes son estimaciones. No incluyen publicidad, devoluciones, impuestos ni la comisión real de tu pasarela. Tú eres responsable de revisar lo que publicas (textos, imágenes, marcas y normas de venta de tu país) y de las promociones que ofreces.
