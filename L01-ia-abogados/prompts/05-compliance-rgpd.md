# Compliance RGPD con IA

## Contexto

Prompt para auditar el cumplimiento del RGPD en una organización, identificar brechas y generar documentación obligatoria. Especialmente relevante cuando la empresa usa sistemas de IA que procesan datos personales. Basado en el capítulo 5 del libro "IA para abogados".

## Prompt completo

```
Actúa como DPO (Delegado de Protección de Datos) senior con experiencia
en el RGPD (Reglamento UE 2016/679) y la LOPDGDD (LO 3/2018).

ORGANIZACIÓN:
- Empresa: [nombre o descripción]
- Sector: [sector]
- Empleados: [número]
- Opera en: [países]
- Tiene DPO designado: [sí / no]
- Usa sistemas de IA: [sí / no, cuáles]

INSTRUCCIONES:

1. AUDITORÍA DE CUMPLIMIENTO
   Evalúa el estado de cumplimiento en estas áreas:

   a) REGISTRO DE ACTIVIDADES DE TRATAMIENTO (Art. 30 RGPD)
      - Existe un RAT actualizado?
      - Incluye todos los tratamientos con IA?
      - Están documentadas las bases de legitimación?

   b) BASES DE LEGITIMACIÓN (Art. 6 RGPD)
      - Cada tratamiento tiene base legal identificada?
      - Los consentimientos cumplen los requisitos (libre, informado,
        específico, inequívoco)?
      - Se usa interés legítimo? Existe evaluación documentada?

   c) DERECHOS DE LOS INTERESADOS (Arts. 15-22 RGPD)
      - Existe procedimiento para ejercicio de derechos?
      - Plazo de respuesta < 1 mes?
      - Se permite la portabilidad de datos?
      - Derecho de oposición a decisiones automatizadas (Art. 22)?

   d) EVALUACIÓN DE IMPACTO (EIPD / DPIA - Art. 35 RGPD)
      - Es obligatoria para algún tratamiento?
      - Tratamiento con IA que perfila personas: EIPD obligatoria
      - Está documentada y actualizada?

   e) TRANSFERENCIAS INTERNACIONALES (Arts. 44-49 RGPD)
      - Se transfieren datos fuera del EEE?
      - Herramientas de IA cloud (OpenAI, Google) implican transferencia?
      - Existe mecanismo legal: decisión de adecuación, CCTs, BCRs?

   f) MEDIDAS DE SEGURIDAD (Art. 32 RGPD)
      - Cifrado de datos en tránsito y reposo
      - Control de acceso
      - Copias de seguridad
      - Plan de respuesta a brechas

2. BRECHAS DETECTADAS
   Para cada brecha, indica:
   - Artículo del RGPD incumplido
   - Severidad: CRÍTICA / ALTA / MEDIA / BAJA
   - Riesgo de sanción (rango de multa aplicable)
   - Acción correctiva recomendada
   - Plazo sugerido de implementación

3. PLAN DE ACCIÓN
   Priorizado por severidad y riesgo de sanción.

Formato: informe estructurado con resumen ejecutivo al inicio.
```

## Output esperado

- Resumen ejecutivo con estado general de cumplimiento (semáforo)
- Tabla de brechas con severidad y acciones correctivas
- Plan de acción priorizado con plazos
- Lista de documentación RGPD que falta por generar

## Variaciones

- **IA y RGPD:** Centrar el análisis en el uso de IA: bases de legitimación para entrenar modelos, transparencia algorítmica (Art. 22), EIPD obligatoria y evaluación del EU AI Act como normativa complementaria.
- **Brecha de seguridad:** Simular la gestión de una brecha de datos personales: notificación a la AEPD en 72h (Art. 33), comunicación a los interesados (Art. 34), documentación y medidas correctivas.
- **Encargado del tratamiento:** Generar la adenda de encargado del tratamiento conforme al Art. 28 RGPD, incluyendo cláusulas sobre subencargados, auditorías y devolución/destrucción de datos.
- **RGPD para PYMEs:** Versión simplificada adaptada a empresas de menos de 250 empleados, con las obligaciones mínimas que deben cumplir.
