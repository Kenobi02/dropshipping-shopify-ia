# Cuestionario inicial (primera vez que se usa la Skill)

Objetivo: conocer el negocio del usuario y, si hace falta, **ayudarlo a crear su tienda**. Se hace en **dos rondas** para no abrumar:

- **Ronda 1 — La tienda.** Va sola y primero, porque lo que sigue depende de la respuesta.
- **Ronda 2 — El negocio.** Todas las preguntas juntas, en un solo mensaje.

Si tu entorno tiene una herramienta de preguntas con opciones, úsala (máximo 4 preguntas por llamada; la opción «Otro» con texto libre suele añadirse sola). Si no, escribe las preguntas como lista numerada con las opciones en letras (a, b, c…). Tono: cercano, corto, sin tecnicismos.

Antes de preguntar, si `workspace/preferencias-dropshipping.json` ya existe: **no repitas el cuestionario**. Muestra un resumen de 3 líneas y pregunta qué quiere hacer hoy (modo Manager).

---

## Ronda 1 — La tienda

**P1. ¿Ya tienes una tienda en Shopify?**
- **Sí, ya la tengo** → llama a `get-shop-info`, confirma nombre y moneda con el usuario y **salta a la Ronda 2**. Solo pregunta el nicho si no se deduce de sus productos.
- **No, necesito ayuda para crearla** → sigue con P2–P4.
- **No lo sé / no tengo idea de por dónde empezar** → explica en 3 líneas qué es esto: *"Shopify es la plataforma donde vive tu tienda online. Yo puedo crear una tienda de vista previa con tu idea; no necesitas pagar nada para verla. Si te gusta, la guardas en tu cuenta."* Luego sigue con P2–P4.

> En el video se muestra la creación de la tienda de forma simple. Aquí la Skill solo la asiste: no inventes pasos que no estén en el conector.

**P2. ¿Cómo se llama o se llamará tu tienda?**
- Opciones: *Ya tengo el nombre* (que lo escriba) · *Propónme opciones*.
- Si pide opciones: usa `generate-business-names` con el nicho (P3) y presenta 5. Si le interesa dominio, usa `generate-domain-names` y **solo di que un dominio está disponible si la herramienta lo comprobó**.
- Como el nombre depende del nicho, si no tiene nombre pregunta P3 primero.

**P3. ¿Cuál es el nicho? (qué quieres vender)**
- Opciones: Mascotas · Hogar y decoración · Belleza y cuidado personal · Tecnología y accesorios · **Otro** (que lo escriba) · **No lo sé** (ofrece investigar tendencias en el Paso 2 de la Skill).
- Si el nicho es de salud o bienestar, avisa una vez: *"En este nicho no puedo escribir promesas médicas («cura», «reduce la ansiedad»); los textos serán sobre uso y características."*

**P4. ¿Qué estilo o tono quieres para la marca?** *(opcional; si no sabe, elige uno acorde al nicho y dilo)*
- Cercano y amigable · Premium y minimalista · Divertido y juvenil · **Otro**.

---

## Ronda 2 — El negocio (todo junto)

**P5. ¿En qué mercados planeas vender?** *(se puede elegir más de uno)*
- Estados Unidos · Canadá · México · República Dominicana · **Otros** (que escriba cuáles, por nombre de país).
- Convierte cada país a su código ISO (US, CA, MX, DO…) y **compáralo con `shop.shipsToCountries`** de la tienda. Los que no estén se informan después en el Paso 1b (ver `mercados.md`).
- Si responde «no sé»: propón empezar por **un solo mercado** (el más fácil de atender) y ampliar luego.
- Si elige **más de uno**, pregunta cuál es el **principal** (será el primero en quedar activo; los demás se crean en borrador).
- Dile que la Skill **creará los mercados que elija** y que las tarifas de envío de cada país las configura él en Shopify (y que puede pedirte ayuda en el chat si tiene dudas).

**P6. ¿En qué moneda quieres mostrar los precios?**
- Una sola moneda para todos (la de la tienda, normalmente USD) *(recomendado para empezar)* · La moneda local de cada mercado · No lo sé *(usar la de la tienda)*.
- Si elige moneda local, avisa: *"Shopify convierte los precios automáticamente y cobrar en esa moneda depende de tu pasarela de pago, que tú configuras."* No prometas nada más.

**P7. Envío estimado por producto.** Usa el texto del Paso 0 de `SKILL.md` (15 USD por defecto; 0 si es envío gratis).

**P8. ¿Cuánto es lo mínimo que quieres ganar por venta?** *(se usa para que los descuentos nunca te dejen en pérdida)*
- *Que no pierda dinero (utilidad 0)* · *Un mínimo en dólares* (que lo escriba) · No lo sé *(usar 0 y decirlo)*.

**P9. ¿Quieres mejorar las imágenes con Higgsfield?** Es de pago; explica lo del Paso 0 de `SKILL.md`. Sí · No · No lo sé *(tratar como No)*.

**P10. Idioma de la tienda.** Español *(por defecto)* · Otro.

---

## Qué guardar (`workspace/preferencias-dropshipping.json`)

Solo datos del **negocio**. Nunca datos de clientes ni claves. Lo guarda `/setup` (o la Skill, si no hay `/setup`); es lo que lee "Prepara mi tienda" para no volver a preguntar.

```json
{
  "tienda": { "existe": true, "nombre": "…", "nicho": "…", "tono": "…" },
  "mercados": [ { "pais": "México", "codigo": "MX", "principal": true } ],
  "moneda": "USD",
  "moneda_local": false,
  "envio_estimado": 15,
  "utilidad_minima": 0,
  "higgsfield": false,
  "idioma": "es"
}
```

Si el usuario responde «no sé» a algo, usa el valor por defecto de arriba **y díselo** en una línea.
