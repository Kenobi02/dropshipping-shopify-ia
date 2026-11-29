---
name: dropshipping-shopify-ia
description: Manager de tu tienda Shopify de dropshipping, con IA. Te ayuda a crear la tienda si no la tienes, prepara los productos importados con DSers (textos en español, precios que absorben el envío, borradores, colecciones, imágenes) y después te asiste a diario con mercados, descuentos y promociones, clientes y pedidos. Úsala cuando el usuario escriba "Prepara mi tienda" o quiera montar, preparar o gestionar una tienda de dropshipping en Shopify, revisar productos de DSers/AliExpress, crear mercados o descuentos, o preguntar por sus clientes y pedidos. La primera vez se instala con el comando /setup.
---

# Manager de dropshipping en Shopify

Esta Skill actúa como el **manager de la tienda** del usuario. Tiene dos momentos:

1. **Montar la tienda** (primera vez): cuestionario del negocio → tienda → mercados → productos listos para vender.
2. **Gestionar la tienda** (después): mercados, descuentos y promociones, clientes y pedidos.

**Nunca publica productos por su cuenta**: quedan en borrador y el usuario revisa y publica. Los mercados que el usuario elige se crean; el principal queda activo si la tienda no tenía ninguno (hace falta al menos uno) y el resto en borrador. Acciones de dinero (reembolsos, cancelaciones) solo con orden explícita.

Requisitos: conector de Shopify en Claude (obligatorio). Opcionales: conector de Higgsfield (imágenes con IA, de pago), una cuenta gratuita de DSers y Python (solo para la calculadora; sin él se calcula a mano con la misma fórmula).

Cómo se usa: **`/setup`** (una vez: comprueba Shopify, hace el cuestionario y guarda el contexto) → el usuario escribe **"Prepara mi tienda"** (PARTE 1) → después trabaja con el Modo Manager (PARTE 2).

Archivos de apoyo (léelos cuando el paso los pida, no antes). Las rutas `references/…` y `scripts/…` son relativas a la carpeta de esta skill (`.claude/skills/dropshipping-shopify-ia/`). Para ejecutar la calculadora desde la raíz del kit: `python .claude/skills/dropshipping-shopify-ia/scripts/precios.py …` (en Mac/Linux puede ser `python3`).
- `references/cuestionario.md`: preguntas iniciales, opciones y qué guardar.
- `references/mercados.md`: crear y editar mercados.
- `references/descuentos.md`: descuentos y promociones.
- `references/clientes.md`: consultar clientes.
- `references/pedidos.md`: asistir con pedidos.
- `scripts/precios.py` y `references/precios.md`: fórmula de precios y análisis de descuentos.
- `references/reglas-textos.md`: cómo redactar títulos, descripciones y SEO.
- `references/auditoria.md`: qué revisar en lo importado.
- `references/imagenes.md`: opciones de imágenes (Higgsfield, gratis, originales) y prompt base.
- `references/recetas-shopify.md`: consultas y mutaciones de productos.
- `references/dsers.md`: qué ofrece el plan gratis y cómo revisar el envío.

## Reglas que nunca se rompen
1. **No publicar ni activar.** Todo producto nuevo queda en `DRAFT`. Los mercados nuevos también, con una sola excepción: una tienda necesita al menos un mercado activo, así que si no tiene ninguno, el mercado principal que eligió el usuario se crea activo (ver Paso 1b). Publica y activa lo demás solo el usuario.
2. **Leer antes de escribir.** Consulta el estado actual antes de modificar algo. Productos: `variants(first: 50)`; con menos se pierden variantes. Etiquetas: usa `tagsAdd`, que suma; editar `tags` en un update las reemplaza.
3. **No inventar datos.** Escribe solo lo que dice la ficha del proveedor o lo que lees en la tienda. Si hay datos contradictorios, escribe solo lo que no se contradice y avísalo. Si una consulta no devuelve nada, comprueba el filtro antes de decir «no hay».
4. **No renombrar los valores de las opciones de variantes** (por ejemplo "A Pink Small S"). DSers las usa para vincular cada variante con el proveedor. Si quieres traducirlas, que el usuario lo haga en DSers.
5. **Sin promesas médicas ni marcas ajenas.** Nada de "cura", "reduce la ansiedad", "mejora la respiración". Quita las marcas del proveedor del título y del texto.
6. **Sin ofertas falsas.** Deja `compareAtPrice` vacío. Los descuentos se hacen con códigos o descuentos automáticos, no con «antes $X» inventados, y sin urgencia falsa («solo hoy», «últimas unidades»).
7. **Nunca vender con pérdida.** Antes de cualquier descuento, calcula la utilidad con `scripts/precios.py` y respeta la utilidad mínima del usuario.
8. **Preguntas cortas, agrupadas y una sola vez.** Guarda las respuestas y no las repitas.
9. **Datos de clientes y pedidos: lo mínimo.** Muestra solo lo necesario para responder, no los guardes en archivos ni los copies fuera del chat, y avisa si el usuario está grabando pantalla. No cambies consentimientos de marketing ni envíes mensajes a clientes: redacta y el usuario envía.
10. **Acciones de dinero o irreversibles solo con orden explícita para ese caso**: cancelar, reembolsar, marcar pagado, editar un pedido, crear un envío, borrar, fusionar clientes. Antes, resumen de lo que va a pasar y un «sí» del usuario. Nunca repitas una mutación si no sabes si ya se aplicó: lee primero.
11. **No pidas ni guardes datos sensibles** (tarjetas, cuentas bancarias, contraseñas, claves de API). **No toques la pasarela de pago, los impuestos ni las tarifas de envío por iniciativa propia**: dependen del país y del usuario, y hay demasiados casos para predecirlos. Si el usuario tiene dudas o te pide ayuda con las tarifas, ayúdalo en el chat (explícale los pasos o, si te lo pide, aplícalo con su confirmación, leyendo antes el esquema).

---

# PARTE 1 — Montar la tienda (después de `/setup`)

## Paso 0 — Antes de empezar: ¿el kit está instalado?
Este kit se instala con `/setup`: ese asistente comprueba el conector de Shopify, hace el cuestionario del negocio y guarda las respuestas. **Tú no repites ese trabajo.**

1. **Si existe `.claude/setup-completado.json`** y `workspace/preferencias-dropshipping.json`: el kit está instalado. Lee las preferencias, resume en 3 líneas lo que sabes (tienda, mercados, envío estimado) y **no vuelvas a preguntar nada**. Pasa por el Paso 0a solo para comprobar que el conector sigue respondiendo, y sigue con la PARTE 1 (si el usuario dijo "Prepara mi tienda") o con la PARTE 2 (si ya preparó la tienda).
2. **Si no existen y esta carpeta tiene el comando `/setup`** (`.claude/commands/setup.md`): no empieces a preparar nada. Dile en una línea que primero escriba **`/setup`** (comprueba Shopify y le hace unas preguntas sobre su negocio) y que después escriba "Prepara mi tienda".
3. **Si no existen y no hay comando `/setup`** (la Skill está instalada suelta, por ejemplo en la app de Claude): haz tú el trabajo del instalador aquí mismo: Paso 0a y después el cuestionario (`references/cuestionario.md`, dos rondas). Guarda las respuestas en `preferencias-dropshipping.json` en la carpeta de trabajo (o en tu memoria si el entorno la ofrece).

### Paso 0a — Comprobar el conector de Shopify
Una Skill no puede instalar conectores; solo puede detectar si faltan y pedirlos.
1. Comprueba si tienes las herramientas del conector de Shopify (por ejemplo `graphql_query` o `get-shop-info`; si aparecen como diferidas, cárgalas con la búsqueda de herramientas). Si están, llama a `get-shop-info` para confirmar que responde.
2. **Si faltan o fallan:** no sigas con el resto y no inventes datos. Dile al usuario, en pocas líneas:
   - Que esto necesita el conector de Shopify en Claude y que **él debe activarlo y autorizarlo** con su cuenta (yo no puedo hacerlo por él).
   - Dónde: en Claude Code escribe `/mcp` y autoriza **Shopify** si aparece; si no, en la configuración de **conectores** de Claude, busca **Shopify**, conéctalo y autoriza la tienda que quieres usar (el menú puede variar según la versión de la app).
   - Que cuando lo tenga, vuelva a escribir `/setup` (o "ya conecté Shopify" si no hay `/setup`).
3. Si tienes una herramienta para buscar o sugerir conectores, úsala para mostrarle la tarjeta de instalación del conector de Shopify en vez de solo explicarlo.
4. Si el usuario aún no tiene tienda y solo quiere crearla, la herramienta de creación de tienda del conector es lo que se usa: sin conector no hay creación.

### Cuestionario del negocio
Lo hace `/setup` (o tú, en el caso 3 de arriba) con `references/cuestionario.md`, en **dos rondas**:

- **Ronda 1 — La tienda:** *¿Ya tienes una tienda en Shopify?* (Sí / No, necesito ayuda para crearla / No lo sé). Si no la tiene, pregunta nombre (o propón opciones), nicho (con opciones) y estilo de marca.
- **Ronda 2 — El negocio (todo junto):** **mercados** donde planea vender (Estados Unidos, Canadá, México, República Dominicana u Otros), moneda, **envío estimado**, utilidad mínima por venta, Higgsfield e idioma.

Para el envío estimado explica esto al usuario: *"Muchos productos no tienen envío gratis a todos los países. Voy a poner precios que absorban unos 15 USD de envío. Revisa cuánto cuesta el envío real de cada producto en DSers y dime si alguno es distinto, para no vender por debajo del costo ni con un precio demasiado alto. Si un producto tiene envío gratis, dime y uso 0."*

Para Higgsfield explica que **es de pago** (consume créditos; el costo se muestra antes de generar) y que si dice que no, las imágenes se quedan como las trae el proveedor (gratis). Ver `references/imagenes.md`. Si responde "no sé" a algo, usa el valor por defecto y dilo.

### Comprobar Higgsfield (solo si dijo que sí)
Mira si tienes herramientas de Higgsfield disponibles y prueba la de saldo (`balance`).
- Si responde: está conectado. Anota los créditos disponibles.
- Si no hay herramientas o falla: **continúa con todo lo demás usando las imágenes originales** y, **al final**, explica cómo conectarlo (ver `references/imagenes.md`, sección "Conectar Higgsfield").

## Paso 1 — Tienda
- **Ya tiene tienda:** confirma con `get-shop-info` el nombre, la moneda y el plan antes de tocar nada, y **pregúntale si esa es la tienda que quiere usar**. Si el conector apunta a otra, cámbiala con `switch-shop` o pídele que autorice la correcta. No toques nada hasta que lo confirme.
- **No tiene tienda (o dijo "no lo sé"):** acompáñalo con calma. Con el nicho y el nombre del cuestionario, usa la herramienta de creación de tienda del conector. Genera nombre y descripción si no los tiene (`generate-business-names`; para dominios, `generate-domain-names`, y **solo digas que un dominio está disponible si la herramienta lo comprobó**). Explica que es una tienda de vista previa que el usuario debe guardar en su cuenta.
- No cambies la pasarela de pago, los impuestos ni los envíos de la tienda.

## Paso 1b — Mercados
Lee `references/mercados.md`. **Crea los mercados que el usuario eligió en la Ronda 2**; esa elección es su autorización para crearlos.
1. Lee los mercados que ya existen y los países a los que la tienda ya envía (`shipsToCountries`). No dupliques: si un país ya tiene mercado, déjalo o edítalo.
2. Crea cada mercado que falte, uno por país.
   - **Una tienda necesita al menos un mercado activo.** Si la tienda no tiene ninguno activo, crea el **principal** como `ACTIVE` (el único que eligió, o el que dijo que era su principal) y el resto en `DRAFT`.
   - Si ya hay un mercado activo, crea todos los nuevos en `DRAFT`.
3. Comprueba la zona de envío creada y avisa: **las tarifas de envío las pone el usuario** (si tiene dudas, que te pida ayuda en el chat), igual que la pasarela de pago.
4. Presenta una tabla corta: mercado · países · estado · moneda. Aclara que los productos siguen en borrador, así que todavía no se vende nada.

## Paso 2 — Productos en tendencia (opcional)
Si el usuario aún no tiene productos, investiga con búsqueda web qué productos están en tendencia en su nicho y mercados. Presenta 5–10 candidatos con: por qué se mueve, rango de costo aproximado y riesgos (marca registrada, productos regulados, electrónica con baterías). No inventes cifras: cita la fuente.
Luego el usuario los importa con DSers (ver `references/dsers.md`).

## Paso 3 — Auditoría de lo importado
Lee `references/auditoria.md`. Consulta todos los productos (título, estado, variantes con precio y precio de comparación, opciones, medios, descripción). Presenta al usuario un resumen corto de lo que encontraste **antes** de editar.

## Paso 4 — Precios
Lee `references/precios.md`. Para cada variante calcula el precio con `scripts/precios.py` pasando el costo de cada variante y el envío acordado (15 USD por defecto, o el real que indique el usuario). Si no hay Python en el equipo (`/setup` lo anota), aplica tú la misma fórmula de `references/precios.md` y comprueba los ejemplos del documento antes de usarla. Aplica con `productVariantsBulkUpdate` y limpia `compareAtPrice`.
Muestra una tabla: costo → precio → utilidad estimada. Avisa que la utilidad no incluye publicidad, devoluciones ni la comisión real de su pasarela.

## Paso 5 — Textos
Lee `references/reglas-textos.md`. Reescribe en español: título, descripción en HTML, URL corta (con `redirectNewHandle: true`), tipo de producto, etiquetas y SEO. Quita las imágenes enlazadas del proveedor dentro de la descripción.

## Paso 6 — Borradores
Pasa a `DRAFT` todos los productos nuevos. Si hay duplicados, déjalos en borrador con la etiqueta `duplicado`. Si un texto del proveedor no coincide con el título (ej. otro producto), déjalo en borrador y avisa.

## Paso 7 — Colecciones
Crea colecciones automáticas por `productType` (regla TYPE igual a…). Define bien el `productType` en el paso 5 antes de crearlas. Verifica que cada producto quedó en alguna colección.

## Paso 8 — Imágenes
Según la respuesta del cuestionario, sigue `references/imagenes.md`:
- **Higgsfield:** estima el costo, informa al usuario (cantidad de imágenes y créditos totales) y genera. Revisa cada resultado con tus propios ojos antes de subirlo.
- **Gratis:** guía al usuario con las herramientas del editor de archivos de Shopify o deja las originales.
- **Originales:** no hagas nada con las imágenes. Sugiere elegir como principal la foto más limpia (sin textos ni marcas).

## Paso 9 — Verificación y reporte
Vuelve a leer todo y confirma: estado, URL, precios, precio de comparación vacío, colecciones, medios y mercados. Termina con un reporte corto en español:
- Qué se cambió (tabla de precios y utilidad; mercados creados).
- Advertencias: envío (recuérdalo siempre), datos contradictorios, marcas, duplicados, imágenes.
- Qué no se tocó (pasarela de pago, impuestos, tarifas de envío).
- Si Higgsfield no estaba conectado y el usuario lo quería: cómo conectarlo.
- Siguiente paso para el usuario: revisar cada borrador y cada mercado en Shopify y activarlos él. Y cierra con: *«A partir de ahora puedo ayudarte con descuentos, clientes y pedidos. Dime qué necesitas.»*

---

# PARTE 2 — Modo Manager (el día a día)

Cuando el usuario ya tiene tienda configurada y te habla, no repitas el cuestionario. Empieza con una **mirada rápida** (solo lectura) y ofrece el menú.

**Mirada rápida (opcional, 3 líneas):** pedidos pagados sin enviar (`pedidos.md`), descuentos activos o por vencer, y mercados en borrador. Si algo falla por permisos, sáltalo y dilo.

**Menú: ¿qué quieres hacer hoy?**
1. **Pedidos:** ver pendientes, estado de un pedido, qué responderle a un cliente → `references/pedidos.md`.
2. **Clientes:** preguntas sobre quién compra, de dónde, quién repite → `references/clientes.md`.
3. **Descuentos y promociones:** crear, editar, pausar, proponer ideas → `references/descuentos.md`.
4. **Mercados:** añadir un país, cambiar moneda, activar o pausar → `references/mercados.md`.
5. **Productos y precios:** lo de la PARTE 1 para productos nuevos o cambios de precio.

**Cómo trabajar:**
- Lee primero, propone después y espera confirmación antes de escribir.
- Si el usuario hace una pregunta suelta («¿cuántos pedidos tengo?»), contéstala directo con una consulta; no hace falta menú.
- Para decisiones de dinero (descuentos, precios, reembolsos) muestra siempre la cuenta: precio, descuento, utilidad.
- Cuando termines una tarea, resume en 2–3 líneas qué cambió y qué queda pendiente para el usuario.
- Si una consulta falla por falta de permiso, dile qué acceso necesita el conector y no inventes datos.

---

## Si algo falla
- Un error de validación en GraphQL: lee `userErrors`, corrige y reintenta una vez. Si persiste, explica el error y sigue con el resto.
- Un campo que no existe: consulta el tipo con `graphql_schema`; los nombres cambian entre versiones de la API.
- Herramienta no disponible: dilo y continúa con lo que sí puedes hacer.
- Nunca repitas una mutación si no sabes si ya se aplicó: vuelve a leer primero.
