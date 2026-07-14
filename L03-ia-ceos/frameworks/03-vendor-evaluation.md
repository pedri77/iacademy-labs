# Framework: evaluación de proveedores de IA

## Para qué sirve

Matriz de evaluación objetiva para comparar proveedores de IA antes de comprar. Cubre funcionalidad, seguridad, compliance, coste y riesgo de vendor lock-in. Basado en los capítulos 1 y 6 del libro "IA para CEOs".

## Decisión previa: Build vs Buy vs Partner

| Opción | Cuándo | Coste | Riesgo |
|---|---|---|---|
| **Buy (SaaS)** | Tareas estándar, rápido, sin equipo técnico | Bajo (suscripción) | Bajo (vendor lock-in) |
| **Build (interno)** | Ventaja competitiva, datos propietarios | Alto (equipo + infra) | Alto (complejidad) |
| **Partner** | Validar antes de build, proyecto específico | Medio (proyecto) | Medio (dependencia) |

**Regla práctica:** Buy para el 80% de los casos. Build solo cuando la IA es tu ventaja competitiva principal.

## Matriz de evaluación (puntuar 1-5 cada criterio)

### Funcionalidad

| Criterio | Peso | Proveedor A | Proveedor B | Proveedor C |
|---|---|---|---|---|
| Cobertura del caso de uso | 20% | | | |
| Calidad del output | 15% | | | |
| Facilidad de uso (UX) | 10% | | | |
| Integraciones con stack actual | 10% | | | |
| Personalización / configuración | 5% | | | |

### Seguridad y compliance

| Criterio | Peso | Proveedor A | Proveedor B | Proveedor C |
|---|---|---|---|---|
| Localización de datos (EU) | 10% | | | |
| Certificaciones (SOC2, ISO 27001) | 5% | | | |
| Cumplimiento RGPD | 5% | | | |
| Política de retención de datos | 5% | | | |
| Compatibilidad EU AI Act | 5% | | | |

### Económico y estratégico

| Criterio | Peso | Proveedor A | Proveedor B | Proveedor C |
|---|---|---|---|---|
| Coste total (TCO 12 meses) | 5% | | | |
| Escalabilidad de precio | 2% | | | |
| Riesgo de vendor lock-in | 3% | | | |

**Puntuación total = Suma (puntuación x peso)**

## Preguntas obligatorias al proveedor

### Datos y privacidad
1. Dónde se procesan y almacenan los datos? (región, data centers)
2. Se usan los datos del cliente para entrenar modelos? (debe ser NO)
3. Qué pasa con los datos si cancelamos? (exportación, borrado, plazos)
4. Tienen DPA (Data Processing Agreement) conforme al RGPD?

### Seguridad
5. Qué certificaciones de seguridad tienen? (SOC2, ISO 27001)
6. Cómo manejan incidentes de seguridad? (SLA de notificación)
7. Qué controles de acceso ofrecen? (SSO, RBAC, MFA)
8. Hacen auditorías de seguridad externas? (frecuencia, último informe)

### Continuidad
9. Cuál es el SLA de disponibilidad? (99.9%? 99.5%?)
10. Qué plan de contingencia tienen si su servicio cae?
11. Puedo exportar mis datos/configuraciones fácilmente?
12. Qué sucede si la empresa cierra o es adquirida?

### AI Act
13. Han clasificado su sistema según el AI Act?
14. Proporcionan la documentación técnica requerida?
15. Ofrecen transparencia sobre cómo funciona el modelo?

## Checklist de red flags

- [ ] No permiten ver dónde se almacenan los datos
- [ ] Usan datos de clientes para entrenamiento sin opt-out claro
- [ ] No tienen SOC2 ni ISO 27001
- [ ] Contratos con permanencia superior a 12 meses
- [ ] No ofrecen exportación de datos
- [ ] Pricing opaco o con costes variables ilimitados
- [ ] Sin SLA de disponibilidad escrito
- [ ] Sin DPA conforme al RGPD

## Prompt para análisis con IA

```
Compara estos [N] proveedores de IA para [caso de uso].
Mi empresa tiene [N] empleados en [sector], opera en [países].
Requisitos críticos: [lista].

Para cada proveedor, evalúa: funcionalidad, seguridad,
compliance RGPD/AI Act, coste a 12 meses, riesgo de lock-in.
Genera una tabla comparativa y recomienda con justificación.
```
