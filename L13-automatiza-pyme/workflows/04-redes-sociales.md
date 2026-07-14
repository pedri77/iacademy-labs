# Programación automática de contenido social
## Descripción
Pipeline que genera, revisa y publica contenido en redes sociales.
## Herramientas
n8n + Buffer/Hootsuite API + Google Sheets + LLM (opcional)
## Pasos
1. **Calendario**: Google Sheets con fechas y temas planificados
2. **Generar**: Crear variaciones de copy para cada red (LinkedIn, X, Instagram)
3. **Revisar**: Enviar borrador por email/Slack para aprobación
4. **Programar**: Publicar vía API de Buffer/LinkedIn
5. **Métricas**: Recoger engagement después de 24h
6. **Reportar**: Resumen semanal con mejores posts
## Nodos n8n
- Schedule → Google Sheets Read → Code (adapt per network) → HTTP (Buffer API) → Wait 24h → HTTP (metrics) → Google Sheets Write
