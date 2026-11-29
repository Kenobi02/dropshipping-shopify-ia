# Skill: Manager de dropshipping con IA en Shopify

Claude como **manager de tu tienda**. Primero la monta contigo: te hace unas preguntas sobre tu negocio, te ayuda a crear la tienda si aún no la tienes, configura tus mercados y deja los productos listos (textos en español, precios con envío incluido, colecciones e imágenes). Después te asiste a diario con **descuentos y promociones, clientes y pedidos**.

No publica tus productos por ti: quedan en borrador y los publicas tú. Crea los mercados que elijas (el principal queda activo si tu tienda no tenía ninguno; el resto en borrador).

## Qué necesitas
1. Claude con el **conector de Shopify** activado (obligatorio). **La Skill no lo instala por ti**: si no lo tienes, te lo pedirá y te dirá cómo conectarlo. Tú lo activas en los conectores de Claude y autorizas tu tienda.
2. Una cuenta de **DSers** (el plan gratuito sirve para empezar) conectada a tu tienda.
3. Opcional: el **conector de Higgsfield** para mejorar imágenes con IA (es de pago; sin él, las imágenes se quedan como vienen del proveedor).

## Cómo instalarla
1. Descarga el ZIP (en GitHub: botón verde **Code → Download ZIP**) y descomprímelo. La carpeta resultante puede llamarse `dropshipping-shopify-ia-main`; no importa, lo que cuenta es que `SKILL.md` esté dentro.
2. En Claude, abre la sección de **Skills** (Ajustes → Capacidades / Skills) y sube la carpeta o el ZIP.
   *(Los menús pueden cambiar según tu versión de Claude.)*
3. Escribe en un chat nuevo, por ejemplo: "Prepara mi tienda de dropshipping con la Skill dropshipping-shopify-ia".

## Qué hace
**La primera vez** te pregunta:
- Si ya tienes tienda en Shopify. Si no, o no sabes cómo, te ayuda a crearla (nombre, nicho, estilo).
- En qué mercados quieres vender (Estados Unidos, Canadá, México, República Dominicana u otros), en qué moneda, cuánto envío estimar y cuánto quieres ganar como mínimo por venta.

**Después, cuando le hables**, puede:
- **Mercados:** crear y editar mercados (en borrador), moneda y activarlos o pausarlos cuando tú lo pidas.
- **Descuentos y promociones:** crear códigos o descuentos automáticos, envío gratis, «compra X lleva Y», por producto, colección o mercado. Calcula antes que no vendas con pérdida.
- **Clientes:** responder preguntas (cuántos, de dónde, quién repite, quién nunca compró).
- **Pedidos:** ver lo pendiente de enviar, el estado de un pedido, redactar la respuesta a un cliente y calcular ventas.
- **Productos:** textos, precios, colecciones e imágenes de lo que importes con DSers.

## Antes de usarla
- **Revisa el envío de cada producto en DSers.** La Skill pone precios que absorben **15 USD de envío** por defecto. Si el envío real es otro, dile a Claude para que recalcule y no vendas por debajo del costo.
- **La pasarela de pago, los impuestos y las tarifas de envío no se tocan por su cuenta.** Dependen de tu país y de tus datos; configúralos tú en Shopify. Si tienes dudas con las tarifas de un país, pídele ayuda a Claude en el chat.
- **Los productos quedan en borrador.** Revísalos y publica tú. Revisa también las tarifas de envío de cada mercado antes de activar más.
- **Si Claude no puede leer tus clientes o pedidos**, casi siempre es una configuración de seguridad de tu cuenta o de la conexión de Shopify. Pregúntale a Claude y te guiará para revisar los permisos.
- **Reembolsos, cancelaciones y cambios de dinero** solo los hace si se lo pides de forma explícita para ese pedido.
- **Datos de tus clientes:** la Skill muestra lo mínimo y no los guarda en archivos. Si grabas la pantalla, ten cuidado con nombres y correos.

## Contenido
- `SKILL.md`: instrucciones que sigue Claude.
- `scripts/precios.py`: calculadora de precios y de descuentos (`python3 scripts/precios.py --costo 4.25 --envio 15`; `--precio 34.99 --descuento 20` para ver qué descuento aguanta un producto).
- `references/`: cuestionario inicial, mercados, descuentos, clientes, pedidos, fórmula de precios, reglas de redacción, auditoría, imágenes, recetas de Shopify y notas de DSers.

## Aviso
Los precios y márgenes son estimaciones. No incluyen publicidad, devoluciones, impuestos ni la comisión real de tu pasarela. Tú eres responsable de revisar lo que publicas (textos, imágenes, marcas y normas de venta de tu país) y de las promociones que ofreces.
