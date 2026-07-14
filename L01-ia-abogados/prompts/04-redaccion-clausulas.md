# Redacción de cláusulas contractuales con IA

## Contexto

Prompt para generar cláusulas contractuales en tres versiones (maximalista, equilibrada y mínima aceptable) adaptadas al derecho español. Ideal para negociaciones donde necesitas alternativas rápidas. Basado en el capítulo 1 del libro "IA para abogados".

## Prompt completo

```
Actúa como abogado mercantilista senior especialista en redacción contractual.

CONTEXTO:
- Tipo de contrato: [prestación de servicios / compraventa / licencia / SaaS / distribución / laboral]
- Mi parte: [prestador / cliente / licenciante / licenciatario / distribuidor]
- Jurisdicción: derecho español
- Sector: [sector de actividad]

CLÁUSULA A REDACTAR: [Tipo de cláusula]

SITUACIÓN ACTUAL:
La cláusula actual dice:
"[texto de la cláusula existente, si la hay]"

Esta cláusula es [desfavorable / incompleta / ausente] para mi parte porque: [motivo].

INSTRUCCIONES:
Redacta 3 versiones alternativas de esta cláusula:

1. VERSIÓN IDEAL (posición maximalista)
   Máxima protección para mi parte. La usaré como punto de partida
   en la negociación.

2. VERSIÓN EQUILIBRADA (compromiso razonable)
   Protege mis intereses pero es aceptable para la contraparte.
   Balance justo que no bloquea la negociación.

3. VERSIÓN MÍNIMA ACEPTABLE (red line)
   Lo mínimo que puedo aceptar. Por debajo de esto, no firmo.

Para cada versión:
- Redacción jurídica completa, lista para incluir en el contrato
- Nota explicativa de qué protege y por qué
- Referencia a legislación aplicable si procede

Las tres versiones deben ser jurídicamente sólidas bajo derecho español.
```

## Output esperado

Tres versiones de la cláusula, cada una con:
- Texto legal completo listo para copiar al contrato
- Nota explicativa para uso interno (no incluir en el contrato)
- Referencia normativa cuando aplique

## Variaciones

- **Cláusula de limitación de responsabilidad:** Especificar caps, exclusiones de daños indirectos, seguros exigidos y carve-outs por negligencia grave o dolo.
- **Cláusula de protección de datos:** Incluir roles (responsable/encargado), medidas técnicas, transferencias internacionales y adenda de encargado del tratamiento conforme al RGPD.
- **Cláusula de propiedad intelectual:** Diferenciar entre obra por encargo (cesión completa), licencia de uso y retención de propiedad con licencia al cliente.
- **Cláusula de resolución:** Incluir causas, preaviso, consecuencias, periodo de transición y efectos sobre datos y propiedad intelectual.
- **Cláusula anti-corrupción:** Para contratos con entidades públicas o en sectores regulados, conforme a la Ley Orgánica 1/2015.
