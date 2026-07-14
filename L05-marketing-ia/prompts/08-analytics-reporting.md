# Analytics y reporting de marketing con IA

## Contexto

Prompt para analizar datos de marketing, generar informes ejecutivos y extraer insights accionables. Basado en el capítulo 9 del libro "Marketing con IA".

## Prompt completo

```
Actúa como analista de marketing senior con experiencia en analytics.

DATOS:
[Pegar datos de Google Analytics, HubSpot, métricas de redes sociales
u otra fuente. Formato CSV o tabla]

PERÍODO: [mes / trimestre / comparativa interanual]

INSTRUCCIONES:

1. RESUMEN EJECUTIVO (5 líneas)
   - Dato más importante del período
   - Tendencia principal (creciendo / estable / decreciendo)
   - Acción recomendada número 1

2. DASHBOARD DE KPIs
   | KPI | Actual | Anterior | Variación | Estado |
   |-----|--------|----------|-----------|--------|
   | Tráfico web | | | | |
   | Leads generados | | | | |
   | Tasa de conversión | | | | |
   | CAC (coste adquisición) | | | | |
   | Email open rate | | | | |
   | Social engagement | | | | |
   | MQL a SQL | | | | |
   | Revenue atribuido | | | | |

3. ANÁLISIS POR CANAL
   Para cada canal activo:
   - Rendimiento vs período anterior
   - Contenido top (qué funcionó mejor)
   - Contenido bottom (qué no funcionó)
   - Recomendación específica

4. ANÁLISIS DE FUNNEL
   - Top of funnel: volumen y calidad de tráfico
   - Middle of funnel: engagement y lead capture
   - Bottom of funnel: conversiones y revenue
   - Dónde está el cuello de botella?

5. INSIGHTS ACCIONABLES
   Lista de 5 acciones concretas basadas en los datos:
   - Qué hacer
   - Por qué (dato que lo sustenta)
   - Impacto esperado
   - Prioridad (1-5)

6. ANOMALÍAS DETECTADAS
   - Picos o caídas inusuales de tráfico
   - Cambios en comportamiento de usuario
   - Métricas que se desvían de la tendencia
```

## Output esperado

- Dashboard de KPIs con semáforo
- Análisis de funnel con cuello de botella identificado
- 5 acciones priorizadas con justificación data-driven
- Anomalías señaladas para investigar

## Variaciones

- **Comparativa de campañas:** Analizar 3-5 campañas y determinar cuál tuvo mejor rendimiento por inversión.
- **Attribution modeling:** Analizar el customer journey y atribuir conversiones a cada touchpoint.
- **Forecast de leads:** Proyectar leads del próximo mes basándose en tendencia histórica y estacionalidad.
- **Competitivo:** Analizar datos públicos de competidores (SimilarWeb, social followers, ranking SEO) y comparar con los propios.
