# Análisis conversacional de ventas con IA

## Contexto

Prompt para analizar transcripciones de llamadas de ventas, identificar patrones y mejorar el proceso comercial. Basado en el capítulo 8 del libro "Marketing con IA".

## Prompt completo

```
Actúa como sales enablement manager analizando llamadas de ventas.

DATOS:
- Tipo de llamada: [discovery / demo / negociación / cierre]
- Producto: [descripción]
- Resultado: [ganada / perdida / en curso]
- Duración: [minutos]

TRANSCRIPCIÓN:
[Pegar transcripción de la llamada o reunión]

INSTRUCCIONES:

1. RESUMEN EJECUTIVO (5 líneas)
   - Objetivo de la llamada
   - Resultado
   - Next steps acordados
   - Probabilidad de cierre estimada (%)

2. ANÁLISIS DE LA CONVERSACIÓN
   - Ratio hablar/escuchar del vendedor (objetivo: <40% hablar)
   - Preguntas abiertas vs cerradas realizadas
   - Momentos clave de la conversación (turning points)
   - Objeciones del prospect y cómo se manejaron

3. NECESIDADES DETECTADAS
   - Pain points mencionados por el prospect
   - Necesidades implícitas (no dichas pero inferidas)
   - Prioridades del prospect (qué le importa más)
   - Budget/timeline/authority/need (BANT)

4. EVALUACIÓN DEL VENDEDOR
   | Criterio | Puntuación (1-5) | Comentario |
   |----------|-----------------|------------|
   | Preparación previa | | |
   | Escucha activa | | |
   | Preguntas de descubrimiento | | |
   | Manejo de objeciones | | |
   | Propuesta de valor | | |
   | Next steps claros | | |

5. RECOMENDACIONES
   - Qué hizo bien el vendedor (reforzar)
   - Qué puede mejorar (con ejemplo concreto)
   - Cómo preparar el siguiente contacto
   - Propuesta de follow-up (email sugerido)

6. INSIGHTS PARA EL PLAYBOOK
   - Objeciones nuevas para documentar
   - Frases del prospect que revelan motivación de compra
   - Competidores mencionados y cómo se posicionaron
```

## Output esperado

- Resumen ejecutivo de la llamada
- Scorecard del vendedor con puntuación
- Necesidades y objeciones catalogadas
- Email de follow-up listo para enviar
- Insights para el playbook de ventas

## Variaciones

- **Batch analysis:** Analizar 10-20 transcripciones y detectar patrones: objeciones más frecuentes, features más preguntadas, razones de pérdida.
- **Coaching 1:1:** Generar feedback constructivo para una sesión de coaching con el vendedor, con ejemplos concretos de la llamada.
- **Win/loss analysis:** Comparar transcripciones de deals ganados vs perdidos e identificar los factores diferenciadores.
- **Competitivo:** Extraer toda la inteligencia competitiva mencionada en las llamadas y consolidarla en un informe.
