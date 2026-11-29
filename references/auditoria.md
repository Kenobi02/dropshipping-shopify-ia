# Auditoría de productos importados

Haz esta revisión **antes de editar** y resume al usuario lo que encontraste.

## Qué consultar por producto
Título, estado, handle, tipo, etiquetas, descripción (HTML), SEO, opciones, **todas** las variantes (`variants(first: 50)`) con precio, precio de comparación y SKU, número de medios y la imagen principal.

## Qué buscar
| Problema | Cómo lo reconoces | Qué hacer |
|---|---|---|
| Título en inglés, larguísimo | Más de 80 caracteres, palabras repetidas | Reescribir (ver reglas-textos) |
| Marca del proveedor | Nombres propios en título, ficha o SEO | Quitar |
| Datos contradictorios | Dos valores para lo mismo en la ficha | Omitir ambos y avisar |
| Precio = costo | El precio de venta coincide con el costo del proveedor | Recalcular |
| Precio de comparación falso | Igual al precio o ~50 % mayor sin motivo | Dejar vacío |
| Duplicados | Mismo título/imagen dos veces | Uno a borrador con etiqueta `duplicado` |
| Imágenes enlazadas en la descripción | `<img src="…alicdn.com…">` | Quitar |
| Texto que no coincide con el producto | El título dice una cosa y la ficha otra | Borrador + avisar |
| Imagen que no coincide con el título | La foto muestra otra forma o función | Corregir título según la foto |
| Variantes con nombres raros | "A Pink Small S", "Beight Silver" | No renombrar; explicar que se traducen en DSers |
| Variantes sin stock o sin precio | Precio 0 o inventario 0 | Avisar |

## Ojo con las variantes
- Productos con muchas variantes: pide todas, no las 10 primeras.
- Cada variante puede tener un costo distinto: calcula precio por variante.

## Entregable de esta fase
Una tabla corta: producto → problemas → acción prevista. No edites hasta que el usuario haya visto el resumen (o haya pedido explícitamente que lo hagas directamente).
