# Análisis de jurisprudencia con IA

## Contexto

Prompt para analizar sentencias, identificar doctrina aplicable y construir argumentaciones jurídicas basadas en jurisprudencia. Útil para preparar escritos y fundamentar dictámenes. Basado en el capítulo 7 del libro "IA para abogados".

## Prompt completo

```
Actúa como abogado litigante senior especializado en [ÁREA: civil / mercantil / laboral / contencioso-administrativo].

CASO:
- Jurisdicción: España
- Materia: [descripción breve del asunto]
- Mi posición: [demandante / demandado / recurrente]
- Hechos relevantes: [resumen de hechos]
- Cuestión jurídica: [pregunta legal concreta]

INSTRUCCIONES:

1. ANÁLISIS DE LA SENTENCIA ADJUNTA
   - Tribunal y fecha
   - Ponente
   - Partes (anonimizadas si procede)
   - Hechos probados relevantes
   - Fundamentos jurídicos clave (citar literalmente los párrafos relevantes)
   - Fallo
   - Doctrina que establece o confirma

2. APLICABILIDAD A MI CASO
   - Similitudes fácticas con mi caso
   - Diferencias relevantes
   - Grado de aplicabilidad: DIRECTA / ANÁLOGA / TANGENCIAL
   - Argumentos a favor de mi posición que se extraen
   - Posibles contraargumentos de la parte contraria

3. LÍNEA JURISPRUDENCIAL
   - Esta sentencia confirma, matiza o contradice la doctrina anterior?
   - Identifica si hay jurisprudencia del TS que consolide esta posición
   - Señala si existen sentencias contradictorias

4. REDACCIÓN PARA ESCRITO
   Genera un párrafo argumentativo que cite esta sentencia
   de forma profesional, listo para incluir en un escrito procesal.

ADVERTENCIA: Verifica siempre las citas. Si no conoces la sentencia
exacta o no puedes confirmar su contenido, indícalo explícitamente.
No inventes referencias jurisprudenciales.

[PEGAR SENTENCIA O DESCRIBIR LA CUESTIÓN]
```

## Output esperado

- Ficha de la sentencia con datos identificativos
- Extracto de fundamentos jurídicos relevantes con citas literales
- Análisis de aplicabilidad al caso concreto
- Párrafo redactado para incluir en escrito procesal

## Variaciones

- **Búsqueda de jurisprudencia:** Pedir que identifique las líneas jurisprudenciales relevantes para una cuestión concreta, indicando los criterios de búsqueda que usarías en CENDOJ, Aranzadi o La Ley.
- **Análisis comparativo:** Adjuntar 2-3 sentencias y pedir un cuadro comparativo de doctrina, diferencias y evolución de la línea jurisprudencial.
- **Jurisprudencia europea:** Añadir análisis de jurisprudencia del TJUE o TEDH cuando la materia tenga dimensión europea (protección de datos, derechos fundamentales, competencia).
- **Para oposiciones:** Adaptar para preparar temas de oposiciones, pidiendo la doctrina consolidada del TS sobre una materia concreta.
