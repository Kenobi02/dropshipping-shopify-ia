# Precios: cómo se calculan

## Idea
Cada precio debe cubrir: **costo del producto + envío + comisión de cobro + margen**.

Como muchos productos de DSers/AliExpress no traen envío gratis a todos los países, la Skill **asume por defecto 15 USD de envío** y lo mete dentro del precio. El usuario debe revisar el envío real en DSers (ver `dsers.md`) y corregirlo:
- Envío real **menor** a 15 → baja el precio (si no, será poco competitivo).
- Envío real **mayor** a 15 → sube el precio (si no, venderá con pérdida o sin ganancia).
- Producto con **envío gratis** → usa `--envio 0`.

## Fórmula

```
costo_total = costo_producto + envio
precio_bruto = (costo_total + comision_fija) / (1 - comision_pct - margen)
precio = max( redondear_hacia_arriba(precio_bruto) - 0.01 , precio_minimo )
utilidad = precio - costo_total - (precio * comision_pct + comision_fija)
```

Valores por defecto:
| Parámetro | Valor | Nota |
|---|---|---|
| Envío estimado | 15.00 | Revisar en DSers |
| Comisión de cobro (porcentaje) | 2.9 % | Referencia; la real depende de la pasarela del usuario |
| Comisión de cobro (fija) | 0.30 | Ídem |
| Precio mínimo | 9.99 | Nunca bajar de aquí |

Margen objetivo según el costo total (producto + envío):
| Costo total | Margen |
|---|---|
| menos de 10 | 55 % |
| de 10 a menos de 40 | 40 % |
| 40 o más | 35 % |

El margen es **después** de la comisión de cobro y **antes** de publicidad, devoluciones e impuestos.

## Uso
Los ejemplos usan la ruta corta `scripts/precios.py`, relativa a la carpeta de la skill. Desde la raíz del kit es `.claude/skills/dropshipping-shopify-ia/scripts/precios.py`, y en Windows el comando suele ser `python` en vez de `python3`. Si no hay Python, aplica tú la fórmula de arriba: da el mismo resultado.
```
python3 scripts/precios.py --costo 4.25                 # envío 15 por defecto
python3 scripts/precios.py --costo 4.25 --envio 9.5     # envío real
python3 scripts/precios.py --csv productos.csv --salida precios.json
```
CSV: columnas `id,costo` y opcional `envio`.

Ejemplos (envío 15): costo 0.94 → 28.99 · 4.25 → 34.99 · 9.85 → 44.99 · 30.80 → 74.99.
Con envío gratis (0): costo 9.85 → 24.99.

## Modo descuentos
Antes de crear cualquier descuento, comprueba cuánto aguanta el producto (ver `descuentos.md`):
```
python3 scripts/precios.py --costo 4.25 --precio 34.99 --descuento 20          # utilidad con 20 % off
python3 scripts/precios.py --costo 4.25 --precio 34.99 --descuento 0 --utilidad-min 5   # descuento máximo
python3 scripts/precios.py --csv productos.csv --descuento 20                  # varios (CSV con columna precio)
```
Fórmula: `utilidad = precio·(1−d)·(1−0.029) − 0.30 − (costo+envío)`. El descuento máximo es el mayor `d` que deja la utilidad en la mínima del usuario (por defecto 0: no perder). Ejemplo (costo 4.25, envío 15, precio 34.99): con 20 % queda una utilidad de 7.63; el máximo sin pérdida es 42 %; con 60 % pierde 5.96 por venta.
Si no pasas `--precio`, usa el precio que calcularía la fórmula normal; **para descuentos usa siempre el precio real de la tienda**.

## Reglas al aplicar
- Un precio por **variante** (cada variante tiene su costo). Lee los costos de la variante, no del producto.
- Termina siempre en .99. Deja `compareAtPrice` vacío (`null`): nada de "antes $X" inventado.
- Si el precio resultante parece fuera de mercado (por ejemplo, un accesorio de 1 USD a 29 USD), **avísalo** al usuario; es su decisión. Sugiere comparar con tiendas similares.
- Si la tienda vende en otra moneda distinta a la del costo, avisa antes de aplicar y no conviertas sin que el usuario dé el tipo de cambio.
- No toques los precios de productos que el usuario no quiso cambiar.
- Los costos que ves en la tienda tras importar con DSers pueden ser el costo del proveedor sin envío. Confírmalo con el usuario.
