# Recetas de Shopify Admin GraphQL (probadas)

Este archivo cubre **productos, imágenes y colecciones**. Las recetas de las demás áreas están en su propio archivo: mercados → `mercados.md`, descuentos → `descuentos.md`, clientes → `clientes.md`, pedidos → `pedidos.md`.

Usa `graphql_query` para leer y `graphql_mutation` para escribir (el host pedirá confirmación al usuario). Antes de usar un campo que no conozcas, consulta el esquema con `graphql_schema`. Nunca inventes IDs: búscalos.

## Leer productos con todo lo necesario
```graphql
query {
  products(first: 30, sortKey: TITLE) {
    nodes {
      id title status handle productType tags
      descriptionHtml
      seo { title description }
      options { name values }
      mediaCount { count }
      variants(first: 50) {
        nodes { id title sku price compareAtPrice selectedOptions { name value } }
      }
    }
    pageInfo { hasNextPage endCursor }
  }
}
```
- Máximo 100 elementos por página.
- `variants(first: 10)` pierde variantes: usa 50.
- `media(last: N)` no funciona sin `before`; usa `media(first: N, reverse: true)` para ver los últimos.
- Campos obsoletos: la API rechaza campos deprecados (ej. `ShopPlan.displayName` → `publicDisplayName`).

## Actualizar un producto (texto, URL, tipo, etiquetas, SEO, estado)
```graphql
mutation($p: ProductUpdateInput!) {
  productUpdate(product: $p) {
    product { id title handle status }
    userErrors { field message }
  }
}
```
Variables:
```json
{ "p": {
  "id": "gid://shopify/Product/123",
  "title": "…", "descriptionHtml": "<p>…</p>",
  "handle": "nuevo-handle", "redirectNewHandle": true,
  "productType": "Mascotas", "tags": ["mascotas","perros"],
  "status": "DRAFT",
  "seo": { "title": "… | Tienda", "description": "…" }
} }
```
Pasa el HTML y los textos por **variables**, no dentro del string de la mutación (evita problemas de comillas).
Puedes agrupar varios `productUpdate` con alias (`a1:`, `a2:`…) en una sola mutación.

## Cambiar precios por variante
```graphql
mutation($v: [ProductVariantsBulkInput!]!) {
  productVariantsBulkUpdate(productId: "gid://shopify/Product/123", variants: $v) {
    productVariants { id price compareAtPrice }
    userErrors { field message }
  }
}
```
```json
{ "v": [ { "id": "gid://shopify/ProductVariant/456", "price": "28.99", "compareAtPrice": null } ] }
```
`compareAtPrice: null` borra el precio de comparación.

## Añadir una imagen y ponerla de principal
```graphql
mutation($p: ProductUpdateInput!, $m: [CreateMediaInput!]) {
  productUpdate(product: $p, media: $m) {
    product { id }
    userErrors { field message }
  }
}
```
```json
{ "p": { "id": "gid://shopify/Product/123" },
  "m": [ { "originalSource": "https://…/imagen.png", "mediaContentType": "IMAGE", "alt": "Descripción en español" } ] }
```
Luego busca el ID de la imagen nueva con `media(first: 1, reverse: true)` y:
```graphql
mutation {
  productReorderMedia(id: "gid://shopify/Product/123",
    moves: [{ id: "gid://shopify/MediaImage/789", newPosition: "0" }]) {
    mediaUserErrors { field message }
  }
}
```
`newPosition` es un texto ("0"). La URL de origen debe ser pública.

## Colecciones automáticas
Usa la herramienta `create-collection` con `ruleSet`:
```json
{ "title": "Mascotas",
  "ruleSet": { "appliedDisjunctively": false,
               "rules": [ { "column": "TYPE", "relation": "EQUALS", "condition": "Mascotas" } ] },
  "sortOrder": "BEST_SELLING" }
```
Para juntar varios tipos en una colección: `appliedDisjunctively: true` y una regla por tipo.
El contador de productos puede tardar unos segundos en actualizarse: vuelve a consultar con `search_collections`.

## Verificar al final
Relee los productos con la primera consulta y confirma estado, handle, tipo, precios, `compareAtPrice` vacío, número de medios y colecciones.
