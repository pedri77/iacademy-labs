# Credit scoring y gestión de riesgo con IA

## Contexto

Prompt para evaluar el riesgo crediticio de clientes, proveedores y contrapartes. Útil para decisiones de concesión de crédito comercial, límites de exposición y seguro de crédito. Basado en el capítulo 7 del libro "IA para CFOs".

## Prompt completo

```
Actúa como analista de riesgo de crédito senior.

DATOS DE LA CONTRAPARTE:
- Nombre: [empresa]
- Sector: [sector]
- Antigüedad: [años]
- Facturación: [X] EUR
- Empleados: [N]
- Relación comercial: [cliente / proveedor / nuevo / existente desde AAAA]

ESTADOS FINANCIEROS:
[Pegar balance y P&L si están disponibles, o indicar datos conocidos]

HISTORIAL DE PAGOS (si disponible):
[Facturas emitidas, importes, fechas de vencimiento, fechas de cobro real]

INSTRUCCIONES:

1. SCORING FINANCIERO
   Evalúa estos factores (puntuar 1-10):
   - Solvencia: ratio de endeudamiento, autonomía financiera
   - Liquidez: ratio corriente, test ácido
   - Rentabilidad: margen EBITDA, ROE
   - Crecimiento: evolución de ventas y beneficios
   - Tamaño y antigüedad: estabilidad empresarial

2. SCORING CUALITATIVO
   - Sector: cíclico, defensivo, en crecimiento, en declive
   - Concentración de clientes: alta dependencia?
   - Management: estabilidad del equipo directivo
   - Información disponible: calidad y actualización de datos

3. SCORING COMPORTAMENTAL (si hay historial)
   - Puntualidad de pago: % pagos a tiempo
   - Tendencia: mejorando, estable, empeorando
   - Incidencias: impagos, devoluciones, reclamaciones

4. PUNTUACIÓN FINAL
   | Factor | Peso | Puntuación | Ponderado |
   |--------|------|-----------|-----------|
   | Financiero | 40% | /10 | |
   | Cualitativo | 30% | /10 | |
   | Comportamental | 30% | /10 | |
   | **TOTAL** | 100% | | **/10** |

5. RECOMENDACIÓN
   - Score 8-10: crédito abierto, límite [X] EUR
   - Score 6-7.9: crédito limitado, revisión semestral
   - Score 4-5.9: pago anticipado o garantías adicionales
   - Score <4: no conceder crédito comercial

6. LÍMITE DE EXPOSICIÓN RECOMENDADO
   Basado en: score x facturación x factor sectorial.
   Máximo recomendado: [X] EUR.
```

## Output esperado

- Scorecard completo con puntuación desglosada
- Recomendación de crédito con límite
- Señales de alerta temprana a monitorizar
- Frecuencia de revisión recomendada

## Variaciones

- **Cartera completa:** Aplicar el scoring a toda la cartera de clientes y generar un mapa de riesgo con concentraciones peligrosas.
- **Proveedor crítico:** Evaluar el riesgo de dependencia de un proveedor clave y plan de contingencia si falla.
- **Deterioro progresivo:** Analizar la evolución del scoring de un cliente a lo largo del tiempo para detectar deterioro antes del impago.
- **Seguro de crédito:** Generar la información necesaria para solicitar cobertura de seguro de crédito (Cesce, Coface, Euler Hermes).
