# Email marketing inteligente con IA

## Contexto

Prompt para crear secuencias de email marketing: bienvenida, nurturing, lanzamiento y reactivación. Basado en el capítulo 3 del libro "Marketing con IA".

## Prompt completo

```
Actúa como especialista en email marketing con experiencia
en automatización y copywriting de conversión.

MI EMPRESA:
- Producto/servicio: [descripción]
- Precio: [rango]
- ICP: [cliente ideal]
- Plataforma de email: [Brevo / Mailchimp / ActiveCampaign / otra]
- Lista actual: [tamaño aproximado]

OBJETIVO:
[Secuencia de bienvenida / Nurturing / Lanzamiento / Reactivación / Carrito abandonado]

INSTRUCCIONES:

1. ESTRATEGIA DE LA SECUENCIA
   - Objetivo de la secuencia
   - Nº de emails
   - Cadencia (días entre emails)
   - Trigger de inicio
   - Condición de salida

2. PARA CADA EMAIL:
   - Subject line (2 opciones para A/B test, < 50 chars)
   - Preview text (< 90 chars)
   - Cuerpo del email:
     * Hook (primera línea)
     * Contenido de valor (no solo vender)
     * CTA principal (1 solo, claro)
     * P.S. (refuerzo opcional)
   - Extensión: máximo 200 palabras por email
   - Día de envío recomendado (L-V) y hora

3. SECUENCIA DE BIENVENIDA (7 emails, 14 días)
   Email 1 (día 0): Bienvenida + entrega lead magnet + expectativas
   Email 2 (día 2): Historia de la marca + valor principal
   Email 3 (día 4): Contenido educativo (pilar 1)
   Email 4 (día 6): Caso de éxito / testimonio
   Email 5 (día 8): Contenido educativo (pilar 2)
   Email 6 (día 11): Objeción principal resuelta
   Email 7 (día 14): Oferta / CTA de conversión

4. MÉTRICAS OBJETIVO
   - Open rate: > 30% (secuencia bienvenida)
   - Click rate: > 5%
   - Unsub rate: < 1% por email
   - Conversion rate del CTA final

Tono: [profesional / cercano / directo / educativo]
Idioma: español (España)
```

## Output esperado

- Secuencia completa de 7 emails con subject lines, cuerpo y CTA
- Diagrama de flujo de la secuencia con triggers y condiciones
- Métricas objetivo por email
- 2 subject lines por email para A/B testing

## Variaciones

- **Nurturing B2B (largo):** Secuencia de 12-15 emails en 60 días, con contenido progresivo que lleva del awareness a la demo.
- **Lanzamiento (5 días):** Secuencia urgente de lanzamiento: anticipación, apertura, testimonios, FAQ/objeciones, cierre.
- **Reactivación:** Secuencia de 3 emails para suscriptores inactivos (>90 días sin abrir): contenido de valor, encuesta y última oportunidad.
- **Post-compra:** Secuencia de onboarding post-venta: confirmación, primeros pasos, soporte, upsell, solicitud de review.
