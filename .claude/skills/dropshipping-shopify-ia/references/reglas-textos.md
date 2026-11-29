# Reglas de redacción

## Título
- Español, claro, máximo ~70 caracteres, sin palabras repetidas ni mayúsculas gritadas.
- Producto + característica principal. Ej.: "Cepillo deslanador profesional para perros y gatos".
- Sin marcas del proveedor ni de terceros (HTC, ENGRANVES, AKARZ…). Si el producto "compatible con MacBook" usa la marca, quítala.
- Sin "2024", "hot sale", "envío gratis".

## Descripción (HTML)
Estructura:
1. Un párrafo corto: qué es y para qué sirve.
2. `<h3>Características</h3>` + `<ul>` con 4–7 puntos tomados de la ficha.
3. `<h3>Especificaciones</h3>` solo si hay datos técnicos útiles (tamaño, voltaje, batería).
4. Una línea con colores/tamaños disponibles y qué incluye.
5. Avisos de uso si aplica.

Reglas:
- Solo datos que aparezcan en la ficha del proveedor. Si dos datos se contradicen (ej. 60 W y 120 W), no uses ninguno y avisa al usuario.
- Sin emojis, sin "Bienvenido a nuestra tienda", sin traducciones literales raras.
- Sin imágenes `<img>` enlazadas desde AliExpress/alicdn dentro de la descripción: se borran.
- Sin promesas médicas o de resultados ("reduce la ansiedad", "adelgaza", "cura"). Para aceites, cosmética y similares, añade precauciones de uso (uso externo, diluir, no ingerir, fuera del alcance de niños, consultar al médico si hay embarazo o tratamiento).
- Electrónica con enchufe: aclara el tipo de enchufe disponible. No afirmes cuál se usa en el país del usuario si no lo has verificado.
- No afirmes certificaciones, garantías ni cancelación de ruido si la ficha no lo dice claramente.

## URL (handle)
Corta, en español, con guiones, sin tildes: `cepillo-deslanador-mascotas`. Usa `redirectNewHandle: true` para conservar el enlace anterior.

## Tipo de producto y etiquetas
- `productType`: una categoría simple y consistente (ej. "Mascotas", "Fitness", "Difusores"). Las colecciones automáticas dependen de esto.
- Etiquetas: 3–5 palabras en minúscula. Duplicados: etiqueta `duplicado`.

## SEO
- Título SEO: máximo 60 caracteres, termina con " | NombreDeLaTienda".
- Meta descripción: máximo 155 caracteres, qué es + beneficio concreto, sin comillas ni emojis.

## Qué no cambiar
- Los valores de las opciones de variantes (colores, tallas, tipos de enchufe).
- Los SKU.
- El proveedor/vendor si el usuario no lo pidió.
