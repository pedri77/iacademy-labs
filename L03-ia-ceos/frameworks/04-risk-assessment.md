# Framework: evaluación de riesgos de IA

## Para qué sirve

Evalúa los riesgos de implementar un sistema de IA en tu organización antes de aprobarlo. Cubre las 5 categorías de riesgo que todo directivo debe considerar. Basado en el capítulo 2 del libro "IA para CEOs".

## Las 3 preguntas obligatorias del directivo

Antes de aprobar cualquier proyecto de IA, responde:

1. **Qué datos usa?** (personales, sensibles, confidenciales, públicos)
2. **Afecta a decisiones sobre personas?** (contratación, crédito, evaluación)
3. **Qué pasa si falla?** (impacto operativo, legal, reputacional)

Si alguna respuesta te preocupa, necesitas análisis adicional.

## Matriz de evaluación de riesgos

### 1. Riesgo de datos

| Factor | Evaluación | Mitigación |
|---|---|---|
| Tipo de datos procesados | Público / Interno / Confidencial / Sensible | Clasificación de datos |
| Datos personales (RGPD) | No / Sí / Sensibles (Art. 9) | EIPD, minimización |
| Dónde se almacenan | EU / Fuera EU / Desconocido | Localización EU |
| Quién tiene acceso | Definido / No definido | RBAC, logs |
| Retención | Política definida / No definida | Política de retención |

**Severidad:** Baja si público, Media si interno, Alta si confidencial, Crítica si sensible.

### 2. Riesgo regulatorio

| Factor | Evaluación | Mitigación |
|---|---|---|
| Clasificación AI Act | Mínimo / Limitado / Alto / Inaceptable | Documentación, registro |
| Sector regulado | No / Sí (finanzas, salud, legal) | Compliance sectorial |
| Afecta a personas (Art. 22 RGPD) | No / Sí | Supervisión humana |
| Rango de multa | <10M EUR / <20M EUR / <35M EUR | Cumplimiento preventivo |

**Severidad:** Varía según clasificación. Alto riesgo = acción obligatoria.

### 3. Riesgo de sesgo

| Factor | Evaluación | Mitigación |
|---|---|---|
| Toma decisiones sobre personas | No / Influye / Decide | Auditoría de sesgo |
| Puede discriminar | No / Posible / Probable | Datos diversos, testing |
| Supervisión humana | Siempre / A veces / Nunca | HITL obligatorio |
| Transparencia del modelo | Explicable / Parcial / Caja negra | Documentación |

**Severidad:** Crítica si decide sobre personas sin supervisión humana.

### 4. Riesgo operativo

| Factor | Evaluación | Mitigación |
|---|---|---|
| Dependencia del negocio | Baja / Media / Alta / Crítica | Redundancia, plan B |
| Plan de contingencia | Existe / Parcial / No existe | Plan de continuidad |
| SLA del proveedor | >99.9% / >99.5% / <99.5% | SLA contractual |
| Supervisión humana disponible | 24/7 / Horario / No definida | Escalación definida |

**Severidad:** Alta si la operación se detiene sin el sistema.

### 5. Riesgo reputacional

| Factor | Evaluación | Mitigación |
|---|---|---|
| Test del periódico | Positivo / Neutro / Negativo | Comunicación proactiva |
| Percepción del cliente | Mejora servicio / Indiferente / Preocupa | Transparencia |
| Riesgo de contenido inapropiado | Bajo / Medio / Alto | Guardrails, filtros |
| Comunicación pública necesaria | No / Recomendable / Obligatoria | Plan de comunicación |

**Severidad:** Alta si el test del periódico es negativo.

## Puntuación final

| Categoría | Peso | Severidad (1-5) | Puntuación |
|---|---|---|---|
| Datos | 25% | | |
| Regulatorio | 25% | | |
| Sesgo | 20% | | |
| Operativo | 15% | | |
| Reputacional | 15% | | |
| **TOTAL** | 100% | | **/5** |

**Decisión:**
- 1.0-2.0: Aprobar con monitorización estándar
- 2.1-3.0: Aprobar con mitigaciones documentadas
- 3.1-4.0: Aprobar solo con HITL y plan de contingencia
- 4.1-5.0: No aprobar sin revisión adicional por comité de IA

## Registro de la evaluación

```
EVALUACIÓN DE RIESGOS IA - [SISTEMA]
Fecha: [dd/mm/aaaa]
Evaluador: [nombre]
Sistema: [nombre y descripción]
Proveedor: [nombre]
Puntuación total: [X/5]
Decisión: [Aprobar / Aprobar con condiciones / No aprobar]
Condiciones: [si aplica]
Próxima revisión: [fecha]
Aprobado por: [nombre y cargo]
```
