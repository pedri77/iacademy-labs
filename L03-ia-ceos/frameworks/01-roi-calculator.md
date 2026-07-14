# Framework: calculadora de ROI de IA

## Para qué sirve

Calcula el retorno de inversión de implementar herramientas de IA en tu empresa. Basado en el capítulo 3 del libro "IA para CEOs" y datos reales de adopción empresarial (McKinsey 2025, Fed Reserve Atlanta 2025).

## Fórmula

```
ROI anual = (Valor generado - Inversión total) / Inversión total x 100
```

## Valor generado

| Componente | Fórmula | Ejemplo (30 emp., 15 usan IA) |
|---|---|---|
| Ahorro de tiempo | Personas x Horas/día x Días laborables x Coste hora | 15 x 1.5h x 220d x 35 EUR = 173.250 EUR |
| Calidad | % reducción errores x Coste medio por error x Errores/año | 20% menos errores = ~8.000 EUR |
| Ingresos adicionales | Capacidad liberada convertida en facturación | Variable |
| Costes evitados | Multas, rotación, compliance | Variable |

**Total valor generado (ejemplo):** ~181.250 EUR/año

## Inversión total

| Componente | Fórmula | Ejemplo |
|---|---|---|
| Licencias IA | Usuarios x Coste/mes x 12 | 15 x 25 USD x 12 = 4.500 USD |
| Formación | Coste del programa (única o anual) | 3.000 EUR |
| Adaptación (mes 1) | Productividad reducida primer mes | 2.000 EUR |
| Gestión y soporte | Horas de coordinación mensual | 1.200 EUR/año |

**Total inversión (ejemplo):** ~10.700 EUR/año

## Cálculo ROI

```
ROI = (181.250 - 10.700) / 10.700 x 100 = 1.594%
```

## Datos de referencia

- **Gasto medio por empleado en IA (2026):** 2.068 USD/año. Top 10%: >2.800 USD.
- **ROI medio de formación IA:** 3.70x por cada EUR invertido.
- **Ahorro medio de tiempo:** 2h/día por empleado que usa IA activamente.
- **Adopción real:** 76% de profesionales usan IA semanalmente, pero solo 25% de empresas tienen estrategia.

## Cómo usar este framework

1. Rellena los campos con datos reales de tu empresa
2. Sé conservador en las estimaciones (mejor sorpresa positiva que negativa)
3. Incluye solo el ahorro que puedes medir (no incluyas "mejora de moral")
4. Presenta al CFO con escenario conservador, base y optimista
5. Define cómo vas a medir el ahorro real tras la implementación

## Plantilla para presentación al board

```
RESUMEN EJECUTIVO: INVERSIÓN EN IA

Inversión solicitada:     [X] EUR/año
Ahorro estimado:          [Y] EUR/año
ROI esperado:             [Z]%
Payback period:           [N] meses
Riesgo principal:         Baja adopción (mitigación: formación)
Alternativa a no invertir: Seguir con proceso actual ([coste actual])
```

## 5 trampas al calcular ROI

1. **Contar ahorro teórico, no real.** Si ahorras 1.5h/día pero nadie sabe qué hacer con ese tiempo, no hay ROI.
2. **Ignorar el coste de adaptación.** El primer mes la productividad baja antes de subir.
3. **Asumir adopción del 100%.** Cuenta con que solo el 60-70% del equipo adoptará activamente.
4. **Olvidar costes ocultos.** Tiempo de IT, gestión del cambio, soporte interno.
5. **No medir el antes.** Sin baseline, no puedes demostrar mejora.
