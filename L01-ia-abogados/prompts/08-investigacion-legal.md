# Investigación legal con IA

## Contexto

Prompt para realizar investigación jurídica sobre una cuestión concreta: identificar normativa aplicable, doctrina, jurisprudencia y opiniones de la AEPD, CNMC u otros reguladores. Basado en los capítulos 5 y 6 del libro "IA para abogados".

## Prompt completo

```
Actúa como abogado investigador senior con acceso a fuentes
jurídicas españolas y europeas.

CUESTIÓN JURÍDICA:
[Describe la pregunta legal concreta que necesitas resolver]

CONTEXTO:
- Sector: [sector de actividad]
- Tipo de cliente: [empresa / particular / administración pública]
- Jurisdicción principal: España (con dimensión UE si aplica)
- Urgencia: [consulta ordinaria / asunto en curso con plazo]

INSTRUCCIONES:

1. MARCO NORMATIVO APLICABLE
   Lista la normativa relevante ordenada jerárquicamente:
   - Derecho de la UE: reglamentos, directivas, decisiones
   - Derecho español: leyes orgánicas, leyes ordinarias, reales decretos
   - Normativa sectorial específica
   - Soft law: guías, recomendaciones, códigos de conducta

   Para cada norma, indica los artículos concretos aplicables.

2. ESTADO DE LA CUESTIÓN
   - Doctrina mayoritaria sobre esta cuestión
   - Posiciones discrepantes si las hay
   - Evolución reciente (últimos 2 años) de la regulación o interpretación
   - Proyectos legislativos en tramitación que puedan afectar

3. JURISPRUDENCIA RELEVANTE
   - Sentencias del TJUE (si hay dimensión europea)
   - Sentencias del TS español
   - Sentencias de audiencias provinciales relevantes
   - Resoluciones de organismos reguladores (AEPD, CNMC, CNMV)

   IMPORTANTE: Indica SIEMPRE si conoces la sentencia con certeza
   o si la estás infiriendo. Nunca inventes referencias.

4. ANÁLISIS Y CONCLUSIÓN
   - Respuesta fundamentada a la cuestión planteada
   - Grado de certeza: ALTA / MEDIA / BAJA
   - Riesgos de la posición adoptada
   - Alternativas si la certeza es baja

5. FUENTES PARA VERIFICAR
   Indica dónde verificar las fuentes citadas:
   - CENDOJ (jurisprudencia)
   - BOE (normativa)
   - EUR-Lex (derecho UE)
   - AEPD.es (resoluciones protección de datos)
   - CNMC.es (resoluciones competencia)
```

## Output esperado

- Informe jurídico de 2-3 páginas con estructura clara
- Marco normativo con artículos concretos
- Jurisprudencia citada con indicación de certeza
- Conclusión fundamentada con grado de certeza
- Lista de fuentes para verificación

## Variaciones

- **Derecho comparado:** Añadir análisis de cómo resuelven la misma cuestión en Francia, Alemania o Reino Unido.
- **Regulación de IA:** Centrar en EU AI Act (Reglamento UE 2024/1689), con análisis de obligaciones según la clasificación de riesgo del sistema de IA.
- **Propiedad intelectual e IA:** Investigar la titularidad de contenido generado por IA, entrenamiento de modelos con datos protegidos y uso de marcas en prompts.
- **Quick opinion:** Versión reducida de 1 página con conclusión directa y 3 fundamentos principales, sin desarrollo extenso.
