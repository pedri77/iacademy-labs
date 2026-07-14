# Detección de fraude y anomalías con IA

## Contexto

Prompt para analizar transacciones y detectar patrones sospechosos de fraude, irregularidades contables o incumplimientos AML. Basado en el capítulo 4 del libro "IA para CFOs".

## Prompt completo

```
Actúa como auditor forense senior especializado en detección de fraude.

DATOS:
- Tipo de análisis: [transacciones bancarias / gastos corporativos / facturas / nóminas]
- Período: [fecha inicio - fecha fin]
- Volumen: [número de transacciones]
- Sector: [sector]
- Normativa: Ley 10/2010 prevención blanqueo (si aplica AML)

DATOS A ANALIZAR:
[Pegar extracto o describir el dataset]

INSTRUCCIONES:

1. DETECCIÓN DE ANOMALÍAS
   Busca estos patrones:

   a) ANOMALÍAS DE IMPORTE
      - Transacciones justo por debajo de umbrales de aprobación
      - Importes redondos inusuales
      - Desviaciones significativas del rango habitual
      - Fraccionamiento de pagos (structuring)

   b) ANOMALÍAS TEMPORALES
      - Transacciones en horarios inusuales o fines de semana
      - Concentración de gastos a final de mes/trimestre
      - Frecuencia anómala con un mismo proveedor

   c) ANOMALÍAS DE CONTRAPARTIDA
      - Proveedores sin actividad previa
      - Proveedores con domicilio en paraísos fiscales
      - Pagos a cuentas personales
      - Proveedores duplicados (variaciones de nombre)

   d) ANOMALÍAS DE APROBACIÓN
      - Autoaprobaciones
      - Aprobaciones fuera de límites de autoridad
      - Cadenas de aprobación saltadas

2. ANÁLISIS BENFORD
   Aplica la ley de Benford al primer dígito de los importes.
   Señala desviaciones significativas que sugieran manipulación.

3. CLASIFICACIÓN DE HALLAZGOS
   Para cada anomalía detectada:
   - Descripción del patrón
   - Riesgo: ALTO / MEDIO / BAJO
   - Posible explicación legítima
   - Acción recomendada (investigar / monitorizar / archivar)

4. INFORME EJECUTIVO
   Resumen para el CFO / comité de auditoría con:
   - Nº total de anomalías detectadas por categoría
   - Top 5 hallazgos por severidad
   - Recomendaciones de acción inmediata

IMPORTANTE: Las anomalías no son prueba de fraude. Son señales
que requieren investigación humana. No acuses, señala.
```

## Output esperado

- Lista de anomalías clasificadas por tipo y severidad
- Análisis de Benford con gráfico de distribución esperada vs real
- Informe ejecutivo para comité de auditoría
- Acciones recomendadas priorizadas

## Variaciones

- **AML/KYC:** Centrar en señales de blanqueo de capitales: operaciones fraccionadas, países de alto riesgo, PEPs, estructuras societarias opacas.
- **Gastos de viaje:** Analizar gastos de viaje de empleados: duplicados, importes inflados, gastos personales, patrones de abuso.
- **Facturación ficticia:** Buscar patrones de facturación circular, proveedores fantasma y facturas sin soporte documental.
- **Auditoría continua:** Configurar reglas de alerta automática que se ejecuten periódicamente sobre nuevas transacciones.
