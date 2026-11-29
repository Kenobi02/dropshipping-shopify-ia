# Imágenes de producto

Tres caminos. El usuario elige en el paso 0 y **tú guardas la respuesta**; no la vuelvas a preguntar.

| Camino | Costo | Automático | Calidad |
|---|---|---|---|
| A. Higgsfield | De pago (créditos) | Sí | Muy buena: fondo limpio, sin textos |
| B. Editor de Shopify | Gratis por tiempo limitado* | No (lo hace el usuario a mano) | Buena para fondo/escena |
| C. Originales del proveedor | Gratis | — | Suelen traer textos, collages y marcas |

*Según la ayuda de Shopify, la generación de medios en el editor de archivos está disponible en todos los planes sin costo adicional "por tiempo limitado". Verifica antes de prometerlo.

Probado y descartado como opción gratuita automática: quitar fondo con un modelo local (rembg). Con fotos de AliExpress que traen banners, textos y mascotas de adorno, el resultado conserva los textos y deja manchas. Solo sirve con fotos que ya son limpias.

---

## A. Higgsfield (de pago)

### Qué decirle al usuario
> "Puedo mejorar las fotos principales con Higgsfield. **Es de pago**: consume créditos de tu cuenta. Antes de generar te digo cuántos créditos cuesta cada imagen y el total. Si prefieres no usarlo, las imágenes se quedan como vienen del proveedor (gratis)."

Costo aproximado: en pruebas (modelo `gpt_image_2_6`, 1 imagen cuadrada con una foto de referencia) costó **alrededor de 0,75 créditos por imagen**. Puede variar: **consulta siempre `estimate_image_cost`** y muestra el número real. El precio en dinero de cada crédito depende del plan del usuario; no lo inventes.
Si la cuenta es gratuita, revisa en los términos de Higgsfield si permite uso comercial antes de publicar las imágenes en una tienda.

### Comprobar conexión
Llama a la herramienta de saldo (`balance`). Si funciona: conectado. Si las herramientas de Higgsfield no existen o dan error: no está conectado → sigue con las imágenes originales y explica al final cómo conectar.

### Flujo (una foto principal por producto)
1. Elige la imagen del producto más clara (sin textos grandes si es posible). Obtén su URL pública de Shopify.
2. `media_import_url` con esa URL → devuelve un `media_id`.
3. `estimate_image_cost` con el modelo `gpt_image_2_6`, `aspect_ratio` `1:1`, el `media_id` en `medias` con rol `image_references` y el prompt base (abajo).
4. Informa el costo total y **espera el visto bueno** si el total es relevante (más de unas pocas imágenes) o si el usuario no lo ha dado.
5. Genera. Máximo **4 generaciones a la vez**: lanza en grupos de 4 y espera con `jobs_wait`.
6. **Mira cada resultado** (descárgalo y ábrelo). Descarta o repite si inventa piezas, cambia forma/colores o añade texto.
7. Súbela a Shopify: `productUpdate` con `media: [{ originalSource, mediaContentType: IMAGE, alt }]` y colócala en la posición 0 con `productReorderMedia` (ver `recetas-shopify.md`).
8. No borres las fotos originales.

### Prompt base
```
Professional e-commerce product photo of this exact {producto en inglés},
same shape and colors as the reference, on a clean soft light-gray studio
background with gentle natural shadow, centered, sharp focus, bright even
lighting, no text, no logos, no brand names, no watermark
```
Ajustes útiles:
- Varias piezas en la referencia: "these exact {productos} together".
- Producto con estuche: "with their charging case".
- Fondo con ambiente (opcional, segunda foto): cambia el fondo por "on a light wooden table in a bright modern living room, soft daylight".
- Texto del alt en español: describe producto + color (ej. "Cepillo deslanador de doble cabezal para perros y gatos, azul y rosa").

### Límites
- La imagen principal muestra un solo color; no refleja todas las variantes.
- La IA puede alterar detalles pequeños. Revisa siempre.
- No generes imágenes de personas reales ni de marcas conocidas.

### Conectar Higgsfield (explícalo al final si no estaba conectado)
1. En la app de Claude abre la configuración de **conectores** y busca **Higgsfield** (el menú exacto puede variar según la app; si no lo encuentras, mira la ayuda de Claude sobre conectores).
2. Autoriza con tu cuenta de Higgsfield. Necesitas una cuenta con créditos.
3. Vuelve a este chat y pídeme "mejora las imágenes con Higgsfield".

---

## B. Editor de archivos de Shopify (gratis, manual)

Claude no puede manejar este editor; guía al usuario:
1. En el admin de Shopify, abre el producto y haz clic en la imagen para abrir el editor de archivos.
2. **Color background**: quita el fondo y pone un color liso (o transparente en PNG).
3. **Generate**: cambia el fondo o la escena con una descripción corta.
4. Guarda y deja esa imagen como principal.

Notas: las imágenes generadas llevan una marca de agua invisible; la resolución de salida es de ~1 megapíxel; funciona de una en una.

---

## C. Originales

No hagas nada. Sugiere elegir como principal la foto con menos texto encima y borrar las que tengan marcas o textos en otro idioma.
