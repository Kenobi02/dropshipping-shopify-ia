---
description: Prepara tu tienda de dropshipping o gestiona el día a día (pedidos, clientes, descuentos, mercados)
argument-hint: "[prepara mi tienda | pedidos | clientes | descuento | mercados]"
---

Ejecuta la skill `dropshipping-shopify-ia` (`.claude/skills/dropshipping-shopify-ia/SKILL.md`) sobre
esta entrada:

$ARGUMENTS

Reglas de arranque:

- **Si no existe `.claude/setup-completado.json`**: el kit aún no está instalado. No empieces a
  preparar nada. Dile en una línea que primero escriba `/setup` (comprueba Shopify y te hace unas
  preguntas sobre tu negocio) y que después vuelva aquí.
- **Si la entrada está vacía, o dice "prepara mi tienda"** (o algo parecido): lee
  `workspace/preferencias-dropshipping.json` y sigue la PARTE 1 de la skill, **sin repetir el
  cuestionario**. Si en `workspace/` ya hay una preparación a medias (productos ya reescritos,
  mercados ya creados), pregunta en una sola línea si quiere continuar donde se quedó.
- **Si la entrada es "pedidos", "clientes", "descuento" o "mercados"** (o una pregunta suelta
  sobre ellos): salta directamente al Modo Manager (PARTE 2) en esa área.
- Antes de cualquier cambio en la tienda, enseña un resumen y espera el "sí" del usuario. No
  publiques nada: los productos quedan en borrador.

Termina con el resumen de la skill y la siguiente acción para el usuario.
