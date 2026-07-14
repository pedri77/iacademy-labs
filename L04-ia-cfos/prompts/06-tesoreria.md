# Gestión de tesorería con IA

## Contexto

Prompt para analizar la posición de tesorería, proyectar cash flow y detectar tensiones de liquidez antes de que ocurran. Basado en el capítulo 9 del libro "IA para CFOs".

## Prompt completo

```
Actúa como tesorero corporativo senior.

DATOS:
- Saldo actual de tesorería: [X] EUR
- Líneas de crédito disponibles: [X] EUR (dispuesto: [Y] EUR)
- Período medio de cobro actual: [N] días
- Período medio de pago actual: [N] días

MOVIMIENTOS PREVISTOS:
[Pegar tabla con cobros y pagos previstos de los próximos 90 días,
o describir los principales: nóminas, proveedores, cuotas préstamo,
cobros de clientes, impuestos]

INSTRUCCIONES:

1. POSICIÓN DE TESORERÍA DIARIA (90 días)
   Genera una tabla con:
   - Saldo inicial del día
   - Cobros previstos
   - Pagos previstos
   - Saldo final del día
   - Alerta si saldo < [umbral mínimo]

2. ANÁLISIS DE GAPS
   - Días con saldo negativo o por debajo del mínimo
   - Importe del déficit máximo
   - Duración del gap
   - Opciones para cubrir: línea de crédito, adelanto cobros, retraso pagos

3. OPTIMIZACIÓN DEL CICLO DE CAJA
   - Cash Conversion Cycle actual (DSO + DIO - DPO)
   - Impacto de reducir DSO en 5 días
   - Impacto de aumentar DPO en 5 días
   - Recomendaciones concretas

4. ALERTAS TEMPRANAS
   Configura alertas para:
   - Saldo por debajo de [X] EUR
   - Cliente que supera [N] días de retraso
   - Concentración >30% en un solo deudor
   - Línea de crédito dispuesta >80%

5. PLAN DE ACCIÓN
   Si hay tensión de tesorería prevista:
   - Acciones a corto plazo (esta semana)
   - Acciones a medio plazo (este mes)
   - Acciones estructurales (este trimestre)
```

## Output esperado

- Tabla de tesorería diaria a 90 días
- Gaps identificados con opciones de cobertura
- Cash Conversion Cycle con escenarios de mejora
- Plan de acción priorizado si hay tensión

## Variaciones

- **Multidivisa:** Añadir análisis de riesgo de tipo de cambio si hay cobros/pagos en otras monedas.
- **Estacional:** Ajustar el modelo para negocios con fuerte estacionalidad (hostelería, retail, agricultura).
- **Pooling de tesorería:** Para grupos de empresas, analizar la posición consolidada y movimientos intercompany.
- **Negociación bancaria:** Generar argumentos para renegociar líneas de crédito basados en el historial de uso y la posición financiera.
