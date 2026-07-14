# Preparación de vista oral con IA

## Contexto

Prompt para preparar una vista judicial: organizar argumentos, anticipar preguntas del tribunal y de la parte contraria, y estructurar el informe oral. Basado en el capítulo 7 del libro "IA para abogados".

## Prompt completo

```
Actúa como abogado litigante senior preparando una vista oral.

DATOS DEL PROCEDIMIENTO:
- Tipo: [juicio ordinario / verbal / apelación / vista de medidas cautelares]
- Jurisdicción: [civil / mercantil / social / contencioso]
- Juzgado: [nombre]
- Mi parte: [demandante / demandado / recurrente / recurrido]
- Fecha de vista: [fecha]

RESUMEN DEL CASO:
[Descripción de hechos, pretensiones y estado del procedimiento]

DOCUMENTOS CLAVE:
[Lista de pruebas documentales aportadas]

TESTIGOS / PERITOS PROPUESTOS:
[Lista con breve descripción de lo que van a declarar]

INSTRUCCIONES:

1. ESTRUCTURA DEL INFORME ORAL
   Genera un esquema para mi intervención:
   - Introducción: encuadre fáctico y jurídico (máximo 2 minutos)
   - Hechos probados: los 3-5 hechos más relevantes para mi posición
   - Fundamentos jurídicos: argumentos principales ordenados por fuerza
   - Petitum: lo que pido al tribunal, de forma clara y concreta

2. PREGUNTAS PARA TESTIGOS
   Para cada testigo, genera:
   - 5 preguntas de interrogatorio directo (mi testigo)
   - 5 preguntas de contrainterrogatorio (testigo de la otra parte)
   - Objetivos de cada pregunta

3. ANTICIPACIÓN DE ARGUMENTOS CONTRARIOS
   - 5 argumentos probables de la parte contraria
   - Contraargumento preparado para cada uno
   - Jurisprudencia de apoyo si es posible

4. PREGUNTAS DEL TRIBUNAL
   - 5 preguntas que el juez podría hacer
   - Respuesta preparada para cada una

5. CHECKLIST PRE-VISTA
   [ ] Documentos originales para exhibición
   [ ] Copias para tribunal y parte contraria
   [ ] Poderes de representación actualizados
   [ ] Jurisprudencia impresa para citar
   [ ] Notas de intervención ordenadas

Formato: esquema con puntos, no texto corrido. Pensado para consultar
durante la vista.
```

## Output esperado

- Esquema de intervención oral en formato de notas (no texto corrido)
- Lista de preguntas para testigos con objetivo de cada una
- Tabla de argumentos contrarios con contraargumentos preparados
- Checklist de preparación completa

## Variaciones

- **Vista de apelación:** Centrar en los motivos del recurso, errores de la sentencia de instancia y petitum específico de la apelación.
- **Medidas cautelares:** Estructurar argumentos sobre fumus boni iuris, periculum in mora y proporcionalidad.
- **Juicio verbal:** Versión condensada para intervenciones de 10-15 minutos, priorizando los argumentos con mayor impacto.
- **Mock trial:** Pedir a la IA que actúe como abogado de la parte contraria y simule su intervención para practicar contraargumentos.
