# SEO y creación de contenido optimizado

## Contexto

Prompt para crear artículos de blog optimizados para SEO: investigación de keywords, estructura del artículo, meta tags y enlazado interno. Basado en el capítulo 2 del libro "Marketing con IA".

## Prompt completo

```
Actúa como especialista SEO senior con experiencia en content marketing.

DATOS:
- Keyword principal: [keyword]
- Keywords secundarias: [lista de 3-5]
- Intención de búsqueda: [informacional / transaccional / navegacional]
- Público objetivo: [descripción]
- Competencia: [URLs de los 3 primeros resultados actuales en Google]
- Nuestro blog: [URL]

INSTRUCCIONES:

1. ANÁLISIS DE COMPETENCIA
   Analiza los 3 primeros resultados para esta keyword:
   - Extensión (palabras)
   - Estructura (H2, H3)
   - Temas que cubren
   - Gaps que dejan (qué no cubren)

2. ESTRUCTURA DEL ARTÍCULO
   Genera un outline optimizado para SEO:
   - Title tag (máximo 60 caracteres, keyword al inicio)
   - Meta description (máximo 155 caracteres, con CTA)
   - H1 (puede diferir del title tag)
   - Estructura H2/H3 completa
   - Extensión recomendada
   - Keyword principal: densidad y ubicación
   - Keywords secundarias: dónde incluirlas

3. INTRODUCCIÓN (primeros 150 palabras)
   Escribe la introducción del artículo:
   - Hook que capte atención
   - Keyword principal en las primeras 100 palabras
   - Promesa de valor (qué va a aprender el lector)
   - Sin relleno ni preámbulos genéricos

4. SCHEMA MARKUP
   Sugiere el schema markup más adecuado:
   - Article / HowTo / FAQ / Review
   - FAQ schema: genera 5 preguntas con respuesta

5. ENLAZADO
   - 3 sugerencias de enlazado interno (artículos relacionados)
   - 3 sugerencias de fuentes externas autoritativas para citar

6. CHECKLIST SEO ON-PAGE
   [ ] Title tag con keyword < 60 chars
   [ ] Meta description con CTA < 155 chars
   [ ] Keyword en H1 y primer H2
   [ ] Keyword en primeras 100 palabras
   [ ] Alt text en imágenes con keyword
   [ ] URL slug corta y descriptiva
   [ ] Enlaces internos (mínimo 3)
   [ ] Enlace externo a fuente autoritativa
   [ ] FAQ schema si aplica
```

## Output esperado

- Análisis de competencia con gaps
- Outline completo con H2/H3
- Introducción lista para usar
- Checklist SEO verificable

## Variaciones

- **GEO (Generative Engine Optimization):** Optimizar para que el contenido aparezca en respuestas de IA (Perplexity, ChatGPT Search): datos estructurados, respuestas concisas, citas de autoridad.
- **Cluster de contenido:** Generar el plan completo de un topic cluster: pilar page + 8-10 artículos satélite con enlazado interno.
- **Actualización de artículo:** Analizar un artículo existente y generar mejoras para recuperar posiciones perdidas.
- **Local SEO:** Adaptar para búsquedas locales: Google Business Profile, keywords con ciudad, schema LocalBusiness.
