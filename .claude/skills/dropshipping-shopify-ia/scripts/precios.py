#!/usr/bin/env python3
"""Calculadora de precios para dropshipping (Skill dropshipping-shopify-ia).

Idea: el precio de venta debe cubrir
  costo del producto + envío estimado + comisión de cobro + margen.

El envío por defecto es 15 USD porque muchos productos de AliExpress/DSers
no tienen envío gratis a todos los países. Cada usuario DEBE revisar el costo
real del envío en DSers y pasarlo con --envio (o columna "envio" en el CSV).
Si el producto ya trae envío gratis, usa --envio 0.

Uso rápido:
  python3 precios.py --costo 4.25
  python3 precios.py --costo 4.25 --envio 9.5
  python3 precios.py --csv productos.csv --salida precios.json

Modo descuentos (cuánto descuento aguanta un producto sin perder dinero):
  python3 precios.py --costo 4.25 --precio 34.99 --descuento 20
  python3 precios.py --costo 4.25 --precio 34.99 --descuento 0 --utilidad-min 5

CSV: columnas "id","costo" y opcionales "envio" (si falta, se usa --envio) y
"precio" (precio actual en la tienda, solo para el modo descuentos).
Moneda: usa la misma moneda del costo (normalmente USD) y de tu tienda.
"""
import argparse
import csv
import json
import math
import sys

ENVIO_POR_DEFECTO = 15.00     # USD estimados; revisa el envío real en DSers
COMISION_PCT = 0.029          # comisión de cobro estimada (porcentaje)
COMISION_FIJA = 0.30          # comisión de cobro estimada (fija por pedido)
PRECIO_MINIMO = 9.99          # nunca vender por debajo de esto


def margen_por_tramo(costo_total: float) -> float:
    """Margen objetivo según el costo total (producto + envío)."""
    if costo_total < 10:
        return 0.55
    if costo_total < 40:
        return 0.40
    return 0.35


def calcular_precio(costo, envio=ENVIO_POR_DEFECTO, margen=None,
                    piso=PRECIO_MINIMO, pct=COMISION_PCT, fijo=COMISION_FIJA):
    """Devuelve dict con precio y utilidad estimada por venta."""
    costo = float(costo)
    envio = float(envio)
    if costo < 0 or envio < 0:
        raise ValueError("costo y envío no pueden ser negativos")
    total = costo + envio
    m = margen_por_tramo(total) if margen is None else float(margen)
    divisor = 1 - pct - m
    if divisor <= 0:
        raise ValueError("margen + comisión debe ser menor que 1 (100%)")
    bruto = (total + fijo) / divisor
    precio = max(math.ceil(bruto) - 0.01, piso)
    precio = round(precio, 2)
    comision = precio * pct + fijo
    utilidad = precio - total - comision
    return {
        "costo": round(costo, 2),
        "envio": round(envio, 2),
        "margen_objetivo": round(m, 2),
        "precio": precio,
        "utilidad": round(utilidad, 2),
        "margen_real_pct": round(100 * utilidad / precio, 1),
    }


def analizar_descuento(precio, costo, envio=ENVIO_POR_DEFECTO, descuento_pct=0.0,
                       utilidad_minima=0.0, pct=COMISION_PCT, fijo=COMISION_FIJA):
    """Qué pasa con la utilidad si se aplica un descuento (en %) a un precio.

    Devuelve la utilidad con ese descuento y el descuento MÁXIMO (en % entero,
    redondeado hacia abajo) que mantiene la utilidad >= utilidad_minima.
    La utilidad_minima por defecto es 0: nunca vender con pérdida.
    """
    precio = float(precio)
    total = float(costo) + float(envio)
    if precio <= 0:
        raise ValueError("el precio debe ser mayor que 0")
    if not 0 <= descuento_pct < 100:
        raise ValueError("el descuento debe estar entre 0 y 100 (sin incluir 100)")
    precio_final = precio * (1 - descuento_pct / 100)
    utilidad = precio_final - total - (precio_final * pct + fijo)
    # utilidad(d) = precio*(1-d)*(1-pct) - fijo - total >= utilidad_minima
    d_max = 1 - (total + fijo + float(utilidad_minima)) / (precio * (1 - pct))
    d_max_pct = max(0, math.floor(d_max * 100)) if d_max > 0 else 0
    return {
        "precio": round(precio, 2),
        "descuento_pct": round(float(descuento_pct), 1),
        "precio_final": round(precio_final, 2),
        "utilidad_con_descuento": round(utilidad, 2),
        "descuento_maximo_pct": d_max_pct,
        "pierde_dinero": utilidad < 0,
        "bajo_minimo": utilidad < float(utilidad_minima),
    }


def _leer_csv(ruta, envio_defecto):
    """Filas (id, costo, envio, precio). 'precio' es opcional (precio actual en tienda)."""
    filas = []
    with open(ruta, newline="", encoding="utf-8") as f:
        for fila in csv.DictReader(f):
            envio = fila.get("envio")
            envio = float(envio) if envio not in (None, "") else envio_defecto
            precio = fila.get("precio")
            precio = float(precio) if precio not in (None, "") else None
            filas.append((fila["id"], float(fila["costo"]), envio, precio))
    return filas


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--costo", type=float, help="costo neto del producto")
    ap.add_argument("--envio", type=float, default=ENVIO_POR_DEFECTO,
                    help="envío por unidad (por defecto 15). Usa 0 si es gratis")
    ap.add_argument("--margen", type=float, default=None,
                    help="margen fijo (0.40 = 40%%). Si se omite, se usa el tramo")
    ap.add_argument("--piso", type=float, default=PRECIO_MINIMO)
    ap.add_argument("--csv", help="archivo CSV con columnas id,costo[,envio][,precio]")
    ap.add_argument("--salida", help="guardar resultados en este JSON")
    ap.add_argument("--precio", type=float, default=None,
                    help="precio ACTUAL de venta (modo descuentos). Si se omite, se calcula")
    ap.add_argument("--descuento", type=float, default=None,
                    help="activa el modo descuentos: porcentaje a aplicar (ej. 20). "
                         "Usa 0 para ver solo el descuento máximo")
    ap.add_argument("--utilidad-min", type=float, default=0.0,
                    help="utilidad mínima por venta que no se quiere bajar (por defecto 0: no perder)")
    a = ap.parse_args(argv)

    if a.csv:
        filas = _leer_csv(a.csv, a.envio)
    elif a.costo is not None:
        filas = [("producto", a.costo, a.envio, a.precio)]
    else:
        ap.error("indica --costo o --csv")

    modo_descuento = a.descuento is not None or a.precio is not None
    resultados = {}

    if modo_descuento:
        d = a.descuento if a.descuento is not None else 0.0
        print(f"{'id':<28}{'precio':>8}{'desc %':>8}{'final':>9}{'utilidad':>10}{'desc máx %':>12}")
        for ident, costo, envio, precio in filas:
            try:
                if precio is None:
                    precio = calcular_precio(costo, envio, a.margen, a.piso)["precio"]
                r = analizar_descuento(precio, costo, envio, d, a.utilidad_min)
            except ValueError as e:
                ap.error(f"{ident}: {e}")
            resultados[ident] = r
            aviso = "  <-- PIERDE DINERO" if r["pierde_dinero"] else (
                "  <-- bajo tu mínimo" if r["bajo_minimo"] else "")
            print(f"{str(ident)[:27]:<28}{r['precio']:>8.2f}{r['descuento_pct']:>8.1f}"
                  f"{r['precio_final']:>9.2f}{r['utilidad_con_descuento']:>10.2f}"
                  f"{r['descuento_maximo_pct']:>12}{aviso}")
    else:
        print(f"{'id':<28}{'costo':>8}{'envío':>8}{'precio':>9}{'utilidad':>10}{'margen':>8}")
        for ident, costo, envio, _ in filas:
            try:
                r = calcular_precio(costo, envio, a.margen, a.piso)
            except ValueError as e:
                ap.error(f"{ident}: {e}")
            resultados[ident] = r
            print(f"{str(ident)[:27]:<28}{r['costo']:>8.2f}{r['envio']:>8.2f}"
                  f"{r['precio']:>9.2f}{r['utilidad']:>10.2f}{r['margen_real_pct']:>7.1f}%")
    if a.salida:
        with open(a.salida, "w", encoding="utf-8") as f:
            json.dump(resultados, f, ensure_ascii=False, indent=2)
        print(f"\nGuardado en {a.salida}", file=sys.stderr)
    print("\nRecuerda: confirma el envío real en DSers antes de publicar.",
          file=sys.stderr)


if __name__ == "__main__":
    main()
