# Descuentos y promociones

Qué puede hacer la Skill: crear, editar, pausar y consultar códigos de descuento y descuentos automáticos (porcentaje, monto fijo, envío gratis, compra X lleva Y), por producto, por colección o por toda la tienda, y limitarlos a un mercado.

## Reglas
1. **Nunca por debajo del costo.** Antes de crear cualquier descuento de producto, calcula cuánto aguanta cada producto:
   ```
   python3 scripts/precios.py --csv productos.csv --descuento 20 --utilidad-min <la del usuario>
   ```
   (CSV con `id,costo,envio,precio` donde `precio` es el precio actual en la tienda.) Si algún producto queda en pérdida o por debajo del mínimo del usuario (`utilidad_minima` en las preferencias), **avísalo y propón** un descuento menor, excluir ese producto o pedir mínimo de compra. La decisión es del usuario.
2. **Sin ofertas falsas.** Un descuento se hace con un código o un descuento automático, **no** subiendo el precio y poniendo un «antes $X». `compareAtPrice` se queda en `null`. No escribas «solo hoy», «últimas unidades» ni cuenta atrás si no es real: si el descuento tiene fecha de fin, puedes decirla.
3. **Pregunta siempre dos cosas antes de crear** (el conector lo exige): **cuándo empieza** (ahora o una fecha) y **quién puede usarlo** (todos o un segmento de clientes). No asumas ninguna.
4. **Muestra un resumen y espera el sí** antes de crear: tipo, valor, a qué productos, mercado, fechas, mínimo de compra, límite de usos, y la utilidad estimada por producto.
5. **Pausar antes que borrar.** Para detener un descuento usa desactivar. Borrar solo si el usuario lo pide con nombre.
6. **Combinación.** Las recetas de abajo dejan los descuentos sin combinar con otros. Si el usuario quiere combinar, explícale en una línea que se suman y vuelve a calcular la utilidad con el total.
7. **El envío gratis cuesta dinero.** Si el usuario ya cobra ~15 USD de envío dentro del precio (ver `precios.md`), un descuento de «envío gratis» no tiene qué absorber: dilo y calcula con `--descuento` cuánto margen queda.

## Elegir el camino más simple
| Quiere… | Usa |
|---|---|
| Un código de **% de descuento** (toda la tienda, productos o una colección) | Herramienta `create-discount` (pide fechas y público, maneja segmentos) |
| Descuento **automático** (sin código), envío gratis, monto fijo, 2x1 / «compra 2 lleva 1», limitar a un mercado | `graphql_mutation` con las recetas de abajo |
| Ver, pausar o borrar descuentos | `graphql_query` / `graphql_mutation` |

## Recetas

### Ver los descuentos existentes
```graphql
query {
  discountNodes(first: 50) {
    nodes {
      id
      discount {
        __typename
        ... on DiscountCodeBasic { title status startsAt endsAt codes(first: 3) { nodes { code } } asyncUsageCount }
        ... on DiscountAutomaticBasic { title status startsAt endsAt }
        ... on DiscountCodeFreeShipping { title status startsAt endsAt }
        ... on DiscountAutomaticFreeShipping { title status startsAt endsAt }
      }
    }
  }
}
```
`__typename` también puede ser `DiscountCodeBxgy` o `DiscountAutomaticBxgy` (compra X lleva Y); para leer sus detalles consulta su tipo con `graphql_schema`.
Estados: `ACTIVE`, `SCHEDULED`, `EXPIRED`.

### Código de % de descuento en productos o colección
```graphql
mutation($d: DiscountCodeBasicInput!) {
  discountCodeBasicCreate(basicCodeDiscount: $d) {
    codeDiscountNode { id }
    userErrors { field message code }
  }
}
```
```json
{ "d": {
  "title": "Bienvenida 10%",
  "code": "BIENVENIDA10",
  "startsAt": "2026-12-01T00:00:00Z",
  "endsAt": null,
  "context": { "all": "ALL" },
  "customerGets": {
    "value": { "percentage": 0.10 },
    "items": { "all": true }
  },
  "appliesOncePerCustomer": true,
  "usageLimit": null,
  "combinesWith": { "orderDiscounts": false, "productDiscounts": false, "shippingDiscounts": false }
} }
```
- `percentage` es una **fracción**: `0.10` = 10 %.
- Solo algunos productos: `"items": { "products": { "productsToAdd": ["gid://shopify/Product/123"] } }`. Una colección: `"items": { "collections": { "add": ["gid://shopify/Collection/456"] } }`.
- Monto fijo en vez de %: `"value": { "discountAmount": { "amount": "5.00", "appliesOnEachItem": false } }`.
- Mínimo de compra: `"minimumRequirement": { "subtotal": { "greaterThanOrEqualToSubtotal": "50.00" } }` o `{ "quantity": { … } }` (consulta `DiscountMinimumQuantityInput`).
- **Limitar a un mercado:** `"context": { "markets": { "add": ["gid://shopify/Market/123"] } }`. A un segmento de clientes: `"context": { "customerSegments": { "add": ["gid://shopify/Segment/…"] } }` (el ID sale de `query { segments(first: 20) { nodes { id name } } }`; no lo inventes. Toda tienda trae segmentos como «Customers who haven't purchased» o «Email subscribers»). `context` admite **una** de las opciones: `all`, `customers`, `customerSegments` o `markets`.

### Descuento automático (sin código)
Igual, con `discountAutomaticBasicCreate(automaticBasicDiscount: $d)`, sin `code` ni `appliesOncePerCustomer` ni `usageLimit`.

### Envío gratis con código
```graphql
mutation($d: DiscountCodeFreeShippingInput!) {
  discountCodeFreeShippingCreate(freeShippingCodeDiscount: $d) {
    codeDiscountNode { id }
    userErrors { field message code }
  }
}
```
Variables: `title`, `code`, `startsAt`, `context: {all: "ALL"}`, `destination: { all: true }` (o `{ countries: { add: ["MX"] } }`), `minimumRequirement` opcional, `maximumShippingPrice` opcional. Variante automática: `discountAutomaticFreeShippingCreate(freeShippingAutomaticDiscount: …)` (sin `code`).

### Compra X, lleva Y
`discountCodeBxgyCreate` / `discountAutomaticBxgyCreate`. Su estructura es más compleja: **lee el esquema** (`graphql_schema`, tipos `DiscountCodeBxgyInput` / `DiscountAutomaticBxgyInput`) y arma la mutación desde ahí.

### Pausar, reactivar, borrar
```graphql
mutation { discountCodeDeactivate(id: "gid://shopify/DiscountCodeNode/123") { userErrors { field message } } }
```
Equivalentes: `discountCodeActivate`, `discountAutomaticDeactivate`, `discountAutomaticActivate`. Borrar: `discountCodeDelete` / `discountAutomaticDelete` (solo bajo orden explícita).

### Editar
`discountCodeBasicUpdate(id:, basicCodeDiscount:)` y `discountAutomaticBasicUpdate(id:, automaticBasicDiscount:)`. Lee primero el descuento y cambia solo lo que el usuario pidió.

## Ideas de promociones listas para proponer (siempre calculando la utilidad)
- **Bienvenida:** código de 5–10 % para primera compra.
- **Mínimo de compra:** «10 % en pedidos de 60 USD o más» sube el ticket promedio.
- **Colección en promoción:** % solo en una colección con buen margen.
- **Descuento por mercado:** un código solo para México, por ejemplo, para probar ese mercado.
- **Recuperar un producto parado:** descuento automático solo en ese producto, con fecha de fin.

Presenta 2–3 opciones, cada una con su utilidad estimada por producto, y deja que el usuario elija. No las crees sin su confirmación.

## Qué decir al terminar
Tabla: nombre · código · valor · alcance · inicio/fin · estado · utilidad estimada por producto. Y una línea: *«El código solo funciona para quien lo conozca; compártelo tú.»*
