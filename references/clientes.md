# Clientes (consultar y responder preguntas del usuario)

La Skill puede **leer** la sección de clientes para responder preguntas del dueño: quién compra, cuánto gasta, de qué país, quién no ha comprado, quién está suscrito a correos.

## Reglas
1. **Solo lectura por defecto.** Responde preguntas. No edites, no borres, no fusiones clientes.
2. **Muestra lo mínimo.** Para contestar «¿quién compró más?» basta nombre, país, pedidos y total gastado. No muestres correo, teléfono ni dirección completa si la pregunta no lo necesita. Si el usuario los pide, dáselos: son sus clientes.
3. **No guardes datos de clientes en archivos** (ni en `preferencias-dropshipping.json` ni en reportes de la carpeta de trabajo) y no los copies a servicios externos. Resume en el chat.
4. **No cambies el consentimiento de marketing** (suscrito / no suscrito) de nadie: es un tema legal y depende de lo que el cliente aceptó. Existen las mutaciones, no las uses.
5. **No envíes mensajes** a clientes. Si el usuario necesita escribirle a alguien, redacta el texto y él lo envía.
6. **Escritura permitida, con confirmación:** añadir **etiquetas** (`tagsAdd`) o una **nota interna** a un cliente, si el usuario lo pide. Nada más sin orden explícita y específica.
7. **Si el usuario está grabando pantalla** (por ejemplo para un video), avísale una sola vez de que van a verse nombres y correos de clientes y ofrécele mostrar solo cifras.

## Recetas (lectura)

### Resumen general
```graphql
query {
  customersCount { count precision }
  ordersCount { count precision }
}
```

### Lista de clientes (los más recientes)
```graphql
query {
  customers(first: 25, sortKey: CREATED_AT, reverse: true) {
    nodes {
      id displayName createdAt numberOfOrders tags state
      amountSpent { amount currencyCode }
      defaultAddress { country city }
      lastOrder { name createdAt displayFulfillmentStatus }
    }
    pageInfo { hasNextPage endCursor }
  }
}
```
Añade `defaultEmailAddress { emailAddress marketingState }` solo si hace falta.

### Buscar y filtrar (`query:`)
Se pasa en el argumento `query` de `customers(...)`:
| Pregunta | Filtro |
|---|---|
| Que ya compraron | `orders_count:>0` |
| Que nunca compraron | `orders_count:0` |
| Compraron más de una vez | `orders_count:>1` |
| Gastaron más de 200 | `total_spent:>200` |
| De un país | `country:Canada` ← **nombre del país en inglés, no el código `CA`** (con `country:CA` no devuelve nada) |
| Con una etiqueta | `tag:VIP` |
Se pueden combinar con `AND`. Si un filtro no devuelve nada, **comprueba que el filtro esté bien** antes de decir «no hay clientes así»: prueba sin filtro o con otra forma.

### Mejores clientes
La API **no permite ordenar por total gastado** (`CustomerSortKeys` solo tiene `CREATED_AT`, `ID`, `LOCATION`, `NAME`, `RELEVANCE`, `UPDATED_AT`). Lo que sí funciona: traer los clientes que han comprado y **ordenar tú** por `amountSpent`:
```graphql
query { customers(first: 100, query: "orders_count:>0") {
  nodes { displayName numberOfOrders amountSpent { amount currencyCode } defaultAddress { country } }
  pageInfo { hasNextPage endCursor } } }
```
Si `hasNextPage` es `true`, sigue paginando con `after: endCursor` hasta terminar antes de decir quién es el mejor cliente. Para una lista corta de «grandes compradores» también sirve el filtro `total_spent:>200`.

### Pedidos de un cliente
```graphql
query($id: ID!) { customer(id: $id) {
  displayName numberOfOrders amountSpent { amount currencyCode }
  orders(first: 10, sortKey: CREATED_AT, reverse: true) { nodes {
    name createdAt displayFinancialStatus displayFulfillmentStatus
    totalPriceSet { shopMoney { amount currencyCode } } } } } }
```

### Segmentos (grupos de clientes que Shopify ya trae)
```graphql
query { segments(first: 20) { nodes { id name } } }
```
Sirven para limitar descuentos (ver `descuentos.md`).

## Responder bien
- Ejemplo de preguntas: «¿cuántos clientes tengo?», «¿de qué países?», «¿quién me ha comprado más de una vez?», «¿a quién le ofrezco un descuento de recompra?».
- Para «¿de qué países?»: agrupa tú los resultados por `defaultAddress.country`, y avisa si hay clientes sin dirección.
- Con pocos datos (por ejemplo menos de 20 clientes) no saques conclusiones fuertes: dilo.
- Si te falta permiso (error de acceso al leer clientes), lo más probable es una configuración de seguridad de la cuenta o de la conexión del usuario. Dile qué acceso falta (clientes), guíalo a revisar los permisos del conector de Shopify en Claude y a volver a autorizarlo si hace falta; no inventes cifras.

## Etiquetar (con confirmación)
```graphql
mutation { tagsAdd(id: "gid://shopify/Customer/123", tags: ["recompra"]) { userErrors { field message } } }
```
`tagsAdd` **suma** etiquetas. No uses `customerUpdate` con `tags` para esto: **reemplaza** todas las que ya tenía.
