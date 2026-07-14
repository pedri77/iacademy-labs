# Dictamen sobre uso de IA en la empresa

## Contexto

Prompt para elaborar un dictamen jurídico sobre la implementación de sistemas de IA en una organización, cubriendo EU AI Act, RGPD, derechos laborales y responsabilidad civil. Basado en los capítulos 4, 5 y 9 del libro "IA para abogados".

## Prompt completo

```
Actúa como abogado senior especialista en regulación tecnológica
y compliance. Elabora un dictamen jurídico sobre la implementación
de un sistema de IA en una empresa.

DATOS DEL SISTEMA DE IA:
- Descripción: [qué hace el sistema]
- Proveedor: [nombre del proveedor o "desarrollo propio"]
- Tipo de IA: [LLM / clasificador / sistema de recomendación / visión artificial]
- Datos que procesa: [tipos de datos, incluir si hay datos personales]
- Usuarios: [empleados / clientes / ambos]
- Decisiones que toma o influye: [describir]
- Sector: [sector de actividad]

DATOS DE LA EMPRESA:
- Empleados: [número]
- Opera en: [países]
- Sector regulado: [sí/no, cuál]

INSTRUCCIONES:

1. CLASIFICACIÓN EU AI ACT (Reglamento UE 2024/1689)
   - Nivel de riesgo: inaceptable / alto / limitado / mínimo
   - Justificación de la clasificación
   - Obligaciones aplicables según el nivel de riesgo
   - Plazos de cumplimiento

2. ANÁLISIS RGPD
   - Base de legitimación para el tratamiento de datos
   - Necesidad de EIPD (evaluación de impacto)
   - Derechos de los interesados afectados (especialmente Art. 22)
   - Transferencias internacionales si usa APIs cloud
   - Medidas técnicas y organizativas necesarias

3. DERECHOS LABORALES
   - Impacto en puestos de trabajo (obligaciones de información)
   - Consulta con representantes de los trabajadores
   - Derechos del Art. 64.4.d) ET (información sobre algoritmos)
   - Negociación colectiva y algoritmos (Art. 91 LOPDGDD)

4. RESPONSABILIDAD CIVIL
   - Régimen de responsabilidad aplicable
   - Directiva de responsabilidad por IA (propuesta)
   - Seguros y coberturas recomendadas
   - Cláusulas contractuales con el proveedor

5. CONCLUSIONES Y RECOMENDACIONES
   - Viabilidad jurídica de la implementación: SÍ / SÍ CON CONDICIONES / NO
   - Acciones previas obligatorias (checklist)
   - Riesgos residuales y mitigaciones
   - Calendario de cumplimiento

Formato: dictamen jurídico formal con encabezado, cuerpo y conclusiones.
Extensión: 3-5 páginas.
```

## Output esperado

- Dictamen jurídico formal con estructura profesional
- Clasificación de riesgo EU AI Act fundamentada
- Análisis RGPD con base de legitimación y medidas requeridas
- Viabilidad jurídica con condiciones y calendario
- Checklist de acciones previas a la implementación

## Variaciones

- **IA en RRHH (alto riesgo):** Centrar en sistemas de screening de CVs, evaluación de empleados o asignación de tareas, que son alto riesgo bajo el EU AI Act.
- **Chatbot de atención al cliente:** Analizar obligaciones de transparencia (Art. 50 EU AI Act: informar que interactúan con una IA), protección de datos de los clientes y responsabilidad por respuestas erróneas.
- **IA generativa para contenido:** Analizar propiedad intelectual del contenido generado, obligaciones de etiquetado de contenido sintético y riesgos de difamación o desinformación.
- **Comparativa de proveedores:** Evaluar las implicaciones jurídicas de elegir entre un proveedor cloud (OpenAI, Anthropic) y una solución self-hosted, especialmente para sectores regulados.
