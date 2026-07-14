# Forecasting y presupuestos con IA

## Contexto

Prompt para generar previsiones financieras, construir presupuestos y analizar escenarios. La IA estructura el modelo y el CFO valida las hipótesis. Basado en el capítulo 2 del libro "IA para CFOs".

## Prompt completo

```
Actúa como FP&A (Financial Planning & Analysis) senior.

DATOS DE LA EMPRESA:
- Sector: [sector]
- Facturación último ejercicio: [X] EUR
- Crecimiento últimos 3 años: [X%, Y%, Z%]
- Margen EBITDA actual: [X%]
- Estacionalidad: [sí/no, describir patrón]

DATOS HISTÓRICOS:
[Pegar P&L mensual de los últimos 12-24 meses, o al menos trimestrales]

INSTRUCCIONES:

1. FORECAST DE INGRESOS (próximos 12 meses)
   - Proyecta ingresos mensuales basándote en:
     a) Tendencia histórica
     b) Estacionalidad detectada
     c) Tasa de crecimiento orgánico estimada
   - Genera 3 escenarios: conservador, base y optimista
   - Documenta las hipótesis de cada escenario

2. PRESUPUESTO DE GASTOS
   - Clasifica gastos en fijos y variables
   - Proyecta cada partida basándote en el patrón histórico
   - Identifica partidas con crecimiento anómalo
   - Sugiere 3 áreas de optimización de costes

3. ANÁLISIS DE ESCENARIOS
   Construye 3 escenarios completos (P&L proyectado):

   CONSERVADOR (-15% vs base):
   - Hipótesis: [pérdida de cliente clave / contracción mercado / etc.]
   - Impacto en EBITDA y cash flow
   - Acciones de contingencia

   BASE:
   - Continuidad de tendencia actual
   - P&L mensual proyectado

   OPTIMISTA (+20% vs base):
   - Hipótesis: [nuevo cliente / lanzamiento producto / expansión]
   - Inversión necesaria
   - Impacto en EBITDA y cash flow

4. ANÁLISIS DE SENSIBILIDAD
   - Qué pasa si el coste de personal sube un 10%?
   - Qué pasa si perdemos el 20% de ingresos del top cliente?
   - Cuál es el punto de break-even?

5. CASH FLOW PROYECTADO
   - Cash flow operativo mensual (12 meses)
   - Meses con posible tensión de tesorería
   - Necesidades de financiación estimadas

Formato: tablas mensuales con totales trimestrales y anuales.
```

## Output esperado

- P&L proyectado mensual en 3 escenarios
- Tabla de sensibilidad con variables clave
- Cash flow mensual con alertas de tesorería
- Lista de hipótesis documentadas para cada escenario

## Variaciones

- **Rolling forecast:** Actualizar mensualmente con datos reales vs presupuesto, recalculando el forecast del resto del año.
- **Forecast por producto/servicio:** Desglosar la proyección por línea de producto si hay datos segmentados.
- **Presupuesto base cero:** Partir de cero y justificar cada partida de gasto en lugar de usar el histórico como base.
- **Modelo de valoración:** Extender el forecast a 5 años para un modelo DCF (Discounted Cash Flow) simplificado.
