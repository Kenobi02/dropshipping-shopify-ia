# Kit Manager de Dropshipping · Empieza aquí — 5 minutos y a preparar tu tienda

Este kit convierte Claude Code en el **manager de tu tienda de dropshipping en Shopify**. Te hace
unas preguntas sobre tu negocio, te ayuda a crear la tienda si aún no la tienes, deja tus productos
listos para vender (textos en español, precios que cubren el envío, colecciones, imágenes) y después
te ayuda cada día con **descuentos, clientes y pedidos**. Nada se publica sin que tú lo revises.
Tres pasos y a trabajar.

## Paso 1 · Lo que necesitas instalado

1. **VS Code** — gratis, en code.visualstudio.com (instalar dándole a "siguiente").
2. La extensión **Claude Code** — en VS Code: Extensiones → busca "Claude Code" → Instalar.
   Necesitarás tu cuenta de Claude (suscripción Pro o superior, o cuenta API de Anthropic).
3. Solo en Windows: **Git para Windows** (git-scm.com/download/win, todo "siguiente") — Claude Code
   lo necesita para funcionar.
4. Una cuenta de **Shopify** y, si vas a importar productos, una cuenta gratuita de **DSers**. Si aún no tienes
   tienda, no pasa nada: el kit te ayuda a crearla.

Opcional: el conector de **Higgsfield** para mejorar las imágenes de tus productos con IA. **Es de
pago** (consume créditos y te dice el costo antes de gastar). Sin él, el kit funciona entero.

## Paso 2 · Abre la carpeta

- Si aún ves el kit dentro del ZIP, descomprímelo (en Windows: clic derecho → "Extraer todo") y
  trabaja siempre con la carpeta extraída.
- En VS Code: `Archivo → Abrir carpeta...` y elige **esta carpeta del kit**, no la carpeta que la
  contiene: Claude Code busca la configuración del kit en la carpeta raíz que abras.
- Abre Claude Code desde el panel lateral. La primera vez te preguntará en inglés *"Do you trust
  the files in this folder?"* — elige **Yes, proceed**. Mientras trabaja te pedirá algún permiso en
  inglés (botones "Allow" o "Yes"): es normal, acéptalos. Los cambios en tu tienda siempre te los
  pide antes.

## Paso 3 · Escribe /setup

El asistente comprueba tu equipo, te pide **conectar Shopify** si aún no lo has hecho (eso lo
autorizas tú con tu cuenta), te hace unas preguntas sobre tu negocio y lo guarda. Solo lo haces una
vez. No toca tu tienda.

Cuando termine, escribe:

```
Prepara mi tienda
```

Y empieza la preparación. Después, para el día a día, basta con hablarle: "¿qué pedidos tengo
pendientes?", "crea un código de 10 % de bienvenida", "añade México como mercado".

## Si algo falla al arrancar

| Lo que ves | Qué significa | Qué hacer |
|---|---|---|
| Claude Code no arranca (Windows) | Falta Git para Windows | Instálalo (git-scm.com/download/win) y reinicia VS Code |
| La extensión pide iniciar sesión | Normal la primera vez | Inicia sesión con tu cuenta de Claude |
| `/setup` no existe o no responde | Has abierto la carpeta equivocada | Cierra y abre la carpeta del kit como raíz (Paso 2) |
| `/setup` dice que falta el conector de Shopify | Shopify aún no está conectado a tu Claude | Escribe `/mcp` y autoriza Shopify, o actívalo en los conectores de tu cuenta de Claude; vuelve a escribir `/setup` |
| "Has alcanzado tu límite de uso" | Límite temporal de tu plan de Claude | Espera a que se restablezca. Al volver di "continúa" |
| Nada de esto funciona | — | Pregunta en la comunidad donde conseguiste el kit, pegando el error tal cual |

¿Más detalle? `README.md` cuenta qué hace el kit, qué necesita y qué avisos tener en cuenta.
