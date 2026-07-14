# Procesamiento automático de facturas
## Descripción
Extrae datos de facturas PDF, los registra en contabilidad y archiva.
## Herramientas
n8n + OCR (Google Vision o Mindee) + Google Sheets/Airtable
## Pasos
1. **Trigger**: Nueva factura en email o carpeta Drive
2. **OCR**: Extraer texto del PDF (proveedor, importe, fecha, IVA)
3. **Validar**: Comprobar formato y datos obligatorios
4. **Registrar**: Insertar en hoja de contabilidad
5. **Archivar**: Mover PDF a carpeta organizada por mes/proveedor
6. **Notificar**: Slack/email al responsable si importe > umbral
## Nodos n8n
- IMAP → Extract PDF → HTTP (OCR API) → Code (parse) → Google Sheets → Move File → IF (>1000€) → Slack
