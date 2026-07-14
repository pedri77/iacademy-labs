# Análisis de ratios financieros con IA

## Contexto

Prompt para que la IA calcule, interprete y contextualice ratios financieros a partir de estados financieros. Incluye análisis temporal, sectorial y sistema de alertas. Basado en el capítulo 1 del libro "IA para CFOs".

## Prompt completo

```
Actúa como controller financiero senior con 15 años de experiencia.

DATOS DE LA EMPRESA:
- Sector: [sector] (código CNAE: [XXXX])
- Facturación: [X] EUR
- Empleados: [N]
- País: España

ESTADOS FINANCIEROS:
[Pegar balance de situación y cuenta de PyG]

INSTRUCCIONES:

1. CÁLCULO DE RATIOS
   Calcula los siguientes ratios con 2 decimales:

   LIQUIDEZ:
   - Ratio de liquidez general (activo corriente / pasivo corriente)
   - Ratio de liquidez inmediata (tesorería + IFT / pasivo corriente)
   - Fondo de maniobra (activo corriente - pasivo corriente)

   SOLVENCIA:
   - Ratio de endeudamiento (pasivo total / patrimonio neto)
   - Ratio de autonomía financiera (patrimonio neto / activo total)
   - Cobertura de intereses (EBITDA / gastos financieros)

   RENTABILIDAD:
   - ROE (beneficio neto / patrimonio neto)
   - ROA (beneficio neto / activo total)
   - Margen EBITDA (EBITDA / ingresos)
   - Margen neto (beneficio neto / ingresos)

   ACTIVIDAD:
   - Período medio de cobro (clientes x 365 / ventas)
   - Período medio de pago (proveedores x 365 / compras)
   - Rotación de activos (ventas / activo total)

2. INTERPRETACIÓN CONTEXTUALIZADA
   Para cada ratio:
   - Valor calculado
   - Referencia sectorial (mediana del sector si la conoces)
   - Evaluación: por debajo / en línea / por encima del sector
   - Tendencia si hay datos de años anteriores

3. SISTEMA DE ALERTAS
   Señala alertas usando estos umbrales:
   - ROJO: ratio de liquidez < 1.0 | endeudamiento > 3x | cobertura intereses < 1.5x
   - AMARILLO: liquidez < 1.5 | PMC crece >15% interanual | margen EBITDA cae >200 pbs
   - VERDE: ratios dentro de rangos saludables

4. ANÁLISIS DUPONT
   Descompón el ROE en: margen neto x rotación de activos x apalancamiento.
   Identifica cuál de los tres componentes está impulsando o frenando la rentabilidad.

5. RESUMEN EJECUTIVO (1 párrafo)
   Conclusión para presentar a dirección.

IMPORTANTE: Verifica los cálculos. Si detectas inconsistencias en
los datos proporcionados, señálalas antes de calcular.

Formato de salida: tablas con valores calculados.
```

## Output esperado

- Tabla de ratios con valores, referencia sectorial y alertas
- Análisis DuPont desglosado
- Resumen ejecutivo de 1 párrafo para dirección

## Variaciones

- **Análisis multiejercicio:** Adjuntar datos de 3-5 ejercicios y pedir evolución temporal con tendencias y puntos de inflexión.
- **Benchmarking competitivo:** Adjuntar datos de 2-3 competidores (de SABI o Registro Mercantil) y pedir comparativa.
- **Alertas de covenants:** Añadir los covenants bancarios de la empresa y pedir que evalúe el cumplimiento actual y la distancia al incumplimiento.
- **Por unidad de negocio:** Si hay datos segmentados, pedir DuPont por línea de negocio para identificar dónde se crea/destruye valor.
