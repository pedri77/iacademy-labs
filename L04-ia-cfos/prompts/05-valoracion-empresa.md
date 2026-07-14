# Valoración de empresa con IA

## Contexto

Prompt para construir un modelo de valoración simplificado de una empresa usando múltiplos y DCF. Útil para operaciones de M&A, rondas de inversión o planificación estratégica. Basado en el capítulo 6 del libro "IA para CFOs".

## Prompt completo

```
Actúa como analista de M&A senior de un banco de inversión.

DATOS DE LA EMPRESA TARGET:
- Sector: [sector]
- Facturación: [X] EUR
- EBITDA: [X] EUR
- Beneficio neto: [X] EUR
- Deuda financiera neta: [X] EUR
- Empleados: [N]
- Crecimiento últimos 3 años: [X%, Y%, Z%]
- País: España

INSTRUCCIONES:

1. VALORACIÓN POR MÚLTIPLOS
   Aplica múltiplos de mercado para el sector:
   - EV/EBITDA: identifica el rango sectorial y aplica
   - EV/Ventas: para empresas con EBITDA negativo o growth
   - PER: precio/beneficio
   
   Para cada múltiplo:
   - Múltiplo bajo (P25 del sector)
   - Múltiplo mediana (P50)
   - Múltiplo alto (P75)
   - Valor resultante = Métrica x Múltiplo - Deuda neta

2. VALORACIÓN DCF SIMPLIFICADA
   - Proyecta FCFF (Free Cash Flow to Firm) a 5 años
   - Hipótesis de crecimiento: [conservador / base / optimista]
   - WACC estimado: [rango para el sector]
   - Valor terminal: Gordon Growth Model con g = [2%]
   - Valor presente de los flujos + valor terminal
   - Descuenta deuda neta para obtener equity value

3. TABLA RESUMEN (Football Field)
   Presenta los rangos de valoración de cada método:

   | Método | Valor mínimo | Valor medio | Valor máximo |
   |--------|-------------|-------------|-------------|
   | EV/EBITDA | | | |
   | EV/Ventas | | | |
   | PER | | | |
   | DCF | | | |
   | **Rango consolidado** | | | |

4. PRIMA / DESCUENTO
   Ajustes al valor por:
   - Prima de control (si es adquisición del 100%)
   - Descuento por iliquidez (si no cotiza)
   - Descuento por dependencia del fundador
   - Prima por sinergias (si las hay)

5. CONCLUSIÓN
   Rango de valoración recomendado con justificación.

ADVERTENCIA: Esto es una estimación. Una valoración formal
requiere due diligence, auditoría y asesoramiento profesional.
```

## Output esperado

- Tabla "football field" con rangos de valoración por método
- DCF con hipótesis explícitas y sensibilidad al WACC
- Conclusión con rango de precio recomendado

## Variaciones

- **Startup pre-revenue:** Usar métodos alternativos: Berkus, scorecard, VC method, basados en tracción y potencial de mercado.
- **SaaS:** Usar múltiplos específicos de SaaS: ARR multiple, Rule of 40, LTV/CAC.
- **Para el vendedor:** Orientar la valoración a maximizar el precio, identificando argumentos para justificar múltiplos por encima de la mediana.
- **Fairness opinion:** Generar un documento de opinión sobre la razonabilidad del precio en una transacción ya pactada.
