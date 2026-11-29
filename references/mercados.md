# Mercados (crear y editar)

Un **mercado** en Shopify agrupa países con su propia moneda, precios, descuentos y envío. Para empezar, la recomendación es **un mercado por país** (más control). Si Shopify rechaza crear más por límites del plan, dilo tal cual al usuario; no hay que adivinar el límite.

## Reglas
- **Crea los mercados que el usuario eligió en el cuestionario.** Elegirlos es su autorización para crearlos; no hace falta volver a preguntar.
- **Estado al crear:** una tienda necesita **al menos un mercado activo**.
  - Si la tienda **no tiene ninguno activo**: el mercado **principal** se crea `ACTIVE` (el único que eligió, o el que dijo que era su principal; si eligió varios y no lo dijo, pregúntalo) y los demás en `DRAFT`.
  - Si **ya hay uno activo**: todos los nuevos van en `DRAFT`.
  - Después de la creación inicial, activar o pausar un mercado se hace solo cuando el usuario lo pide por su nombre.
- **Lee antes de crear.** Una tienda nueva ya suele traer mercados (por ejemplo su país). No dupliques: si existe, edítalo.
- **No toques tarifas ni zonas de envío, impuestos ni pasarela por iniciativa propia.** Al crear un mercado Shopify genera una zona de envío «Zone for Market(…)». Léela para avisar, pero las tarifas las pone el usuario en *Configuración → Envíos y entrega*. Hay demasiados países y casos para predecirlos: si el usuario tiene dudas, que te pregunte en el chat y lo ayudas (pasos, o aplicarlo con su confirmación leyendo antes el esquema de `deliveryProfile`).
- **No convertir precios por tu cuenta.** Si activa moneda local, la conversión la hace Shopify; no recalcules precios con un tipo de cambio inventado (ver `precios.md`).
- **No prometas que se puede cobrar o enviar a un país** solo porque el mercado exista: depende de la pasarela y del envío que configure el usuario.

## 1. Leer lo que hay
```graphql
query {
  shop { currencyCode shipsToCountries enabledPresentmentCurrencies }
  markets(first: 50) {
    nodes {
      id name handle status type
      conditions { regionsCondition { applicationLevel
        regions(first: 50) { nodes { __typename ... on MarketRegionCountry { code name } } } } }
      currencySettings { baseCurrency { currencyCode } localCurrencies }
    }
  }
}
```
`shipsToCountries` son los países a los que la tienda ya envía. Compáralos con los mercados pedidos en el cuestionario:
- País **en** `shipsToCountries` → ya hay zona de envío.
- País **fuera** → al crear el mercado Shopify intentará crear su zona; después **vuelve a leer** `deliveryProfiles` (receta 5) para comprobarlo y avisa al usuario de que debe revisar las tarifas.

## 2. Crear un mercado (`DRAFT`, o `ACTIVE` si es el principal y la tienda no tiene ninguno activo)
```graphql
mutation($input: MarketCreateInput!) {
  marketCreate(input: $input) {
    market { id name status }
    userErrors { field message code }
  }
}
```
```json
{ "input": {
    "name": "México",
    "status": "DRAFT",
    "conditions": { "regionsCondition": {
      "applicationLevel": "SPECIFIED",
      "regions": [ { "countryCode": "MX" } ] } }
} }
```
- Códigos de país en ISO: `US`, `CA`, `MX`, `DO`…
- Nombre del mercado en español, igual que el país.
- Varios países en un mismo mercado: añade más objetos en `regions`.
- Moneda local (solo si el usuario la pidió): añade `"currencySettings": { "localCurrencies": true }`. Para dejar la moneda base de la tienda no pongas nada.

## 3. Editar un mercado
```graphql
mutation($id: ID!, $input: MarketUpdateInput!) {
  marketUpdate(id: $id, input: $input) {
    market { id name status }
    userErrors { field message code }
  }
}
```
Campos útiles de `MarketUpdateInput`: `name`, `handle`, `status` (`ACTIVE`/`DRAFT`), `currencySettings { localCurrencies roundingEnabled baseCurrency }`, `discountsToAdd` / `discountsToDelete`, `webPresencesToAdd` / `webPresencesToDelete`, `catalogsToAdd` / `catalogsToDelete`.
Para **añadir o quitar países** de un mercado, usa `conditions` con `conditionsToAdd` / `conditionsToDelete` (mismo formato `regionsCondition` que al crear):
```json
{ "id": "gid://shopify/Market/123",
  "input": { "conditions": { "conditionsToAdd": { "regionsCondition": {
    "applicationLevel": "SPECIFIED", "regions": [ { "countryCode": "DO" } ] } } } } }
```
Antes de escribir una variante que no esté aquí, consulta el tipo con `graphql_schema`.

## 4. Activar o pausar
Solo cuando el usuario lo pida por nombre de mercado: `marketUpdate` con `status: ACTIVE` (o `DRAFT` para pausar). Antes de activar, dile en una línea qué debe tener listo: tarifas de envío del país y pasarela de pago. No pauses el **último** mercado activo de la tienda.

## 5. Comprobar el envío del mercado (solo lectura)
```graphql
query {
  deliveryProfiles(first: 5) {
    nodes { id name default
      profileLocationGroups { locationGroupZones(first: 25) {
        nodes { zone { name countries { code { countryCode } } } } } } }
  }
}
```

## 6. Borrar
`marketDelete` existe, pero **no lo uses** salvo orden explícita y específica del usuario («borra el mercado X»). Pausar (`DRAFT`) casi siempre es mejor.

## Qué decir al terminar
Tabla corta: mercado · países · estado · moneda. Luego, en una frase: *"El mercado principal quedó activo y los demás en borrador. Revisa en Shopify las tarifas de envío de cada país y tu pasarela de pago antes de activar más; si tienes dudas, pídeme ayuda aquí. Tus productos siguen en borrador, así que todavía no se vende nada."*

## Notas para México y República Dominicana
No afirmes plazos, costos de envío ni métodos de pago de ningún país. Si el usuario pregunta, indica que se revisa en DSers (costo de envío por país) y en la configuración de pagos de Shopify.
