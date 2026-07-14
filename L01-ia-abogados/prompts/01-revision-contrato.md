# Revisión de contrato con IA

## Contexto

Prompt para que un LLM (Claude, ChatGPT, Gemini) actúe como abogado mercantilista senior y realice una revisión completa de un contrato. Extrae cláusulas clave, identifica riesgos y genera un memo ejecutivo. Basado en el capítulo 1 del libro "IA para abogados".

## Prompt completo

```
Actúa como abogado mercantilista senior revisando un contrato.

Soy abogado in-house de una empresa de [SECTOR] con [N] empleados.
Reviso este contrato desde la perspectiva de [PARTE: comprador/vendedor/prestador/cliente].

Haz una revisión completa del contrato adjunto:

1. EXTRACCIÓN DE CLÁUSULAS CLAVE
   Para cada cláusula, indica:
   - Número de cláusula y título exacto
   - Resumen en 2-3 líneas
   - Evaluación de riesgo: BAJO / MEDIO / ALTO
   - Motivo de la evaluación de riesgo

   Cláusulas a extraer:
   - Objeto y alcance
   - Precio y condiciones de pago
   - Duración y renovación
   - Limitación de responsabilidad
   - Indemnización
   - Confidencialidad
   - Propiedad intelectual
   - Resolución y terminación
   - Ley aplicable y jurisdicción
   - Protección de datos

   Si alguna cláusula NO está presente en el contrato, indícalo
   explícitamente como "Cláusula AUSENTE" con riesgo ALTO.

2. IDENTIFICACIÓN DE RIESGOS
   Organiza los riesgos en tres categorías:
   - CRÍTICOS (requieren renegociación)
   - SIGNIFICATIVOS (requieren modificación)
   - MENORES (aceptables con revisión)

   Para cada riesgo indica: cláusula afectada, riesgo concreto
   para mi parte y redacción alternativa sugerida.

3. MEMO EJECUTIVO
   Genera un resumen de 1 página para dirección con:
   - Resumen del contrato
   - Top 3 riesgos principales
   - Recomendación: firmar / negociar / no firmar
   - Puntos de negociación prioritarios

Legislación aplicable: derecho español.
Formato de salida: profesional, directo, sin jerga innecesaria.

[PEGAR CONTRATO AQUÍ]
```

## Output esperado

1. Tabla con columnas: Cláusula, Núm., Resumen, Riesgo, Motivo
2. Lista de riesgos clasificados por severidad con redacciones alternativas
3. Memo ejecutivo de 1 página con recomendación clara

## Variaciones

- **Revisión rápida (5 min):** Pedir solo las 3 cláusulas más peligrosas, las 3 ausentes más críticas, puntuación de riesgo 1-10 y recomendación firmar/negociar/no firmar.
- **Para no-abogados:** Cambiar el rol a "Explica este contrato en lenguaje claro a un CEO/CTO" y pedir: qué acepto, qué puedo/no puedo hacer, cuánto me puede costar, puedo salirme y qué debería preocuparme.
- **Por tipo de contrato:** Añadir cláusulas específicas según el tipo: SaaS (SLA, disponibilidad, exit plan), laboral (no competencia, inventos del empleado), inmobiliario (cargas, servidumbres, arras), distribución (territorio, exclusividad, objetivos mínimos).
