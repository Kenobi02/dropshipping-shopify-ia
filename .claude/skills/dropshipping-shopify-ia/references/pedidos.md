# Pedidos (asistir al usuario)

La Skill puede **leer** los pedidos para ayudar al dueño: qué hay pendiente, el estado de un pedido, qué responderle a un cliente, y calcular cuánto se ganó.

**Contexto del dropshipping:** cuando entra un pedido, el usuario lo envía al proveedor desde **DSers** (pedido en AliExpress) y después pone el número de seguimiento. La Skill **no puede hacer pedidos al proveedor**: ayuda a ver qué falta y a preparar la respuesta al cliente.

## Reglas
1. **Lectura libre; escritura con permiso.** Leer pedidos no necesita confirmación. Todo lo que cambie un pedido, sí.
2. **Acciones que NO se hacen salvo orden explícita para ese pedido concreto** («cancela el #1004»): cancelar (`orderCancel`), reembolsar (`refundCreate`), marcar como pagado (`orderMarkAsPaid`), editar el pedido (`orderEdit…`), cerrar/reabrir, crear envío (`fulfillmentCreate`), borrar (`orderDelete`, **no usar**), capturar un pago. Antes: resumen de lo que va a pasar (pedido, cliente, importe, si se avisa al cliente) y espera un «sí».
3. **Nunca repitas una acción si no sabes si ya se aplicó**: vuelve a leer el pedido primero.
4. **Avisos al cliente:** cualquier acción que pueda enviar un correo al cliente (cancelar, reembolsar, enviar seguimiento) se **pregunta antes**: «¿aviso al cliente?».
5. **Reembolsos y cancelaciones son dinero y reputación del usuario.** Ofrece la información (estado, `refundable`, importe) y deja que decida él.
6. **Datos personales:** igual que en `clientes.md`. Muestra solo lo necesario, no los guardes en archivos y avisa si se está grabando pantalla.
7. **No inventes plazos de entrega.** Usa el seguimiento real (`trackingInfo`) o dile que lo consulte en DSers/AliExpress.
8. **No toques la pasarela de pago** ni sus comisiones.

## Recetas (lectura)

### Pedidos pendientes de enviar (lo primero que hay que mirar)
```graphql
query {
  orders(first: 50, sortKey: CREATED_AT, reverse: true,
         query: "fulfillment_status:unfulfilled AND financial_status:paid") {
    nodes {
      id name createdAt test
      displayFinancialStatus displayFulfillmentStatus
      totalPriceSet { shopMoney { amount currencyCode } }
      discountCodes
      shippingAddress { country city }
      customer { displayName }
      lineItems(first: 10) { nodes { title quantity sku variantTitle } }
      risk { recommendation }
    }
    pageInfo { hasNextPage endCursor }
  }
}
```
Presenta una tabla corta: pedido · fecha · país · productos · total. Si `test: true`, es un pedido de prueba: dilo. Si `risk.recommendation` no es `NONE`, avísalo antes de que el usuario compre al proveedor.

### Un pedido en detalle (para responder a un cliente)
```graphql
query($q: String!) {
  orders(first: 1, query: $q) { nodes {
    id name createdAt cancelledAt note tags
    displayFinancialStatus displayFulfillmentStatus returnStatus
    refundable statusPageUrl
    totalPriceSet { shopMoney { amount currencyCode } }
    totalRefundedSet { shopMoney { amount currencyCode } }
    shippingAddress { name address1 city province country zip }
    customer { displayName }
    lineItems(first: 20) { nodes { title variantTitle quantity } }
    fulfillments { status trackingInfo { number company url } }
    transactions { kind status gateway }
  } }
}
```
Variables: `{ "q": "name:#1002" }`.
- `statusPageUrl` es el enlace de seguimiento **del cliente**: trae una clave de acceso. No lo pegues en reportes ni lo compartas sin que el usuario lo pida.
- `fulfillments` vacío = todavía no se ha enviado.

### Resumen de ventas de un periodo
```graphql
query { orders(first: 100, query: "created_at:>=2026-11-01 AND financial_status:paid") {
  nodes { name totalPriceSet { shopMoney { amount currencyCode } } discountCodes } } }
```
Suma tú los importes y di cuántos pedidos y cuánto vendió. **Ventas ≠ ganancia:** para estimar utilidad usa `scripts/precios.py` con el costo de cada producto y avisa de que no incluye publicidad, devoluciones ni impuestos. Si hay más de 100 pedidos, pagina con `pageInfo`.

### Pedidos con descuento, devueltos o con problemas
| Pregunta | Filtro en `query:` |
|---|---|
| Usaron un código | `discount_code:BIENVENIDA10` |
| Sin pagar | `financial_status:pending` |
| Reembolsados | `financial_status:refunded` |
| Un número | `name:#1002` |
| Desde una fecha | `created_at:>=2026-11-01` |

## Escritura permitida (con confirmación)

### Nota interna o etiqueta
```graphql
mutation { tagsAdd(id: "gid://shopify/Order/123", tags: ["comprado-en-dsers"]) { userErrors { field message } } }
```
Para una nota: `orderUpdate(input: { id, note })`. **Cuidado:** `orderUpdate` con `tags` **reemplaza** todas las etiquetas; usa `tagsAdd` para sumar. Lee la nota actual antes de cambiarla y conserva lo que ya decía.

Etiquetas útiles que puede proponer: `comprado-en-dsers`, `enviado`, `problema`, `reembolso-pendiente`.

### Acciones de dinero y envío
Solo bajo orden explícita (regla 2). Antes de escribir la mutación, consulta su esquema con `graphql_schema` (`refundCreate`, `orderCancel`, `fulfillmentCreate`): sus campos cambian entre versiones de la API. Para marcar un pedido como enviado con seguimiento hace falta el `fulfillmentOrder` del pedido (campo `fulfillmentOrders` en la consulta de detalle) y los datos de seguimiento que dé el usuario. No los inventes.

## Ayuda con mensajes al cliente
Cuando el usuario pregunte «¿qué le digo a este cliente?»:
1. Lee el pedido (receta de detalle).
2. Redacta un mensaje corto, amable y en el idioma del cliente, con solo lo que se sabe (estado real, seguimiento si existe).
3. No prometas fechas. Si no hay seguimiento todavía, di que se está preparando y que se le avisará con el número.
4. Entrégalo como texto para que el usuario lo copie y lo envíe. **No lo envíes tú.**

Casos típicos: «¿dónde está mi pedido?», «quiero cambiar la dirección» (solo si aún no se envió; la dirección se cambia en Shopify y en DSers), «llegó dañado» (pedir fotos; el reembolso lo decide el usuario), «quiero cancelar» (depende de si ya se compró al proveedor).

## Si falta permiso
Si leer pedidos devuelve un error de acceso, lo más probable es una configuración de seguridad de la cuenta o de la conexión del usuario. Dile qué acceso falta (pedidos), guíalo a revisar los permisos del conector de Shopify en Claude y a volver a autorizarlo si hace falta. No inventes cifras. Si ves menos pedidos de los que el usuario espera, dilo en vez de dar por buena la cifra.
