# Lead generation y prospecting con IA

## Contexto

Prompt para identificar prospects, personalizar outreach y diseñar secuencias de prospección B2B. Basado en el capítulo 6 del libro "Marketing con IA".

## Prompt completo

```
Actúa como SDR (Sales Development Representative) senior en ventas B2B.

MI EMPRESA:
- Producto/servicio: [descripción]
- Precio: [rango]
- ICP (cliente ideal):
  * Sector: [sectores objetivo]
  * Tamaño: [empleados / facturación]
  * Cargo del decisor: [CEO / CTO / CMO / etc.]
  * País: [España / LATAM / etc.]
- Propuesta de valor: [1 frase]

PROSPECT:
- Empresa: [nombre]
- Sector: [sector]
- Tamaño: [empleados]
- Persona de contacto: [nombre, cargo]
- LinkedIn: [URL si disponible]
- Web: [URL]

INSTRUCCIONES:

1. RESEARCH DEL PROSPECT
   Analiza la empresa y la persona:
   - Retos probables de su sector en 2026
   - Pain points que nuestro producto resuelve
   - Trigger events recientes (noticias, funding, contrataciones)
   - Conexiones comunes o puntos de afinidad

2. SECUENCIA DE OUTREACH (5 touchpoints, 14 días)

   Touchpoint 1 (día 1): Email frío
   - Subject line personalizado (< 40 chars)
   - Cuerpo: 3-4 líneas máximo
   - Personalización real (no "vi tu perfil y me pareció interesante")
   - CTA: pregunta, no petición

   Touchpoint 2 (día 3): Conexión LinkedIn
   - Nota de conexión (< 300 chars)
   - Sin pitch en la nota

   Touchpoint 3 (día 5): Seguimiento email
   - Aportar valor (insight, dato, artículo relevante)
   - No repetir el primer email

   Touchpoint 4 (día 8): Mensaje LinkedIn
   - Compartir contenido relevante
   - Pregunta abierta

   Touchpoint 5 (día 14): Email de cierre
   - Break-up email amable
   - Dejar puerta abierta

3. REGLAS DE PERSONALIZACIÓN
   - Mencionar algo específico de la empresa (no genérico)
   - Conectar su situación con un resultado que hemos logrado
   - Máximo 100 palabras por email
   - Nunca adjuntar PDF ni presentación en el primer contacto
   - Siempre dar antes de pedir

4. MÉTRICAS OBJETIVO
   - Open rate: > 40%
   - Reply rate: > 10%
   - Meeting rate: > 3%
```

## Output esperado

- Research del prospect con insights relevantes
- 5 mensajes listos para enviar (3 emails + 2 LinkedIn)
- Cada mensaje personalizado con datos reales del prospect

## Variaciones

- **Outbound en frío masivo:** Generar templates con variables de personalización ({nombre}, {empresa}, {sector}) para usar con herramientas como Lemlist o Apollo.
- **Inbound follow-up:** Secuencia para leads que han descargado un recurso, asistido a un webinar o visitado la web.
- **Referral:** Pedir introducción a un contacto mutuo para llegar al decisor.
- **Account-based marketing:** Secuencia multi-stakeholder para una cuenta objetivo, con mensajes diferentes para CEO, CTO y CMO.
