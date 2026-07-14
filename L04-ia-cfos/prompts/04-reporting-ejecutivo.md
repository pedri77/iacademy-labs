# Reporting ejecutivo con IA

## Contexto

Prompt para generar informes financieros ejecutivos a partir de datos en bruto. Transforma tablas de números en narrativa que el CEO y el board pueden entender. Basado en el capítulo 5 del libro "IA para CFOs".

## Prompt completo

```
Actúa como CFO presentando resultados al consejo de administración.

DATOS:
[Pegar P&L del mes/trimestre y comparativa con presupuesto y año anterior]

INSTRUCCIONES:

Genera un informe ejecutivo de 1 página con esta estructura:

1. HEADLINE (1 frase)
   El dato más relevante del período en una frase de impacto.

2. SEMÁFORO DE KPIs
   Para cada KPI, indica: valor actual, objetivo, vs año anterior,
   y semáforo (verde/amarillo/rojo).

   | KPI | Actual | Objetivo | vs Año ant. | Estado |
   |-----|--------|----------|-------------|--------|
   | Ingresos | | | | |
   | EBITDA | | | | |
   | Margen neto | | | | |
   | Cash flow operativo | | | | |
   | DSO (días cobro) | | | | |
   | Endeudamiento | | | | |

3. TOP 3 BUENAS NOTICIAS
   Las 3 métricas o hechos más positivos del período.

4. TOP 3 ALERTAS
   Las 3 métricas o situaciones que requieren atención.

5. OUTLOOK
   Perspectiva para el próximo trimestre en 2-3 líneas.

6. DECISIONES QUE NECESITAMOS
   Lista de decisiones que el board necesita tomar
   basándose en estos datos.

Tono: directo, sin rodeos, orientado a acción.
Extensión: máximo 1 página (imprimible).
No uses jerga financiera innecesaria. El board no son todos financieros.
```

## Output esperado

- Informe de 1 página con semáforo visual de KPIs
- Narrativa que explica los números, no solo los muestra
- Lista accionable de decisiones para el board

## Variaciones

- **Monthly close report:** Versión mensual para el equipo de dirección, con más detalle por departamento y comparativa con presupuesto.
- **Investor update:** Versión para inversores con métricas SaaS (MRR, churn, CAC, LTV) si aplica.
- **Flash report:** Versión ultra-resumida de 5 líneas con los 5 datos más importantes del mes, para enviar por email el día 3 de cada mes.
- **Departamental:** Adaptar para informes de un departamento específico (ventas, operaciones, marketing) con KPIs propios del área.
