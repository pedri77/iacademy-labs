# Due diligence automatizada con IA

## Contexto

Prompt para automatizar la revisión masiva de documentos en procesos de due diligence (M&A, KYC/AML). La IA clasifica documentos, extrae datos clave y detecta red flags. Basado en el capítulo 2 del libro "IA para abogados".

## Prompt completo

```
Actúa como abogado senior especialista en M&A realizando una due diligence legal.

CONTEXTO:
- Operación: [adquisición / fusión / inversión / joint venture]
- Target: empresa de [SECTOR] con [N] empleados y [X] EUR de facturación
- Mi parte: [compradora / vendedora / inversora]
- Jurisdicción: España (derecho mercantil español)

DOCUMENTOS ADJUNTOS:
[Pegar documento o describir el lote de documentos]

INSTRUCCIONES:

1. CLASIFICACIÓN DEL DOCUMENTO
   - Tipo: contrato / acta / estado financiero / licencia / litigio / otro
   - Fecha del documento
   - Partes involucradas
   - Relevancia para la operación: ALTA / MEDIA / BAJA

2. EXTRACCIÓN DE DATOS CLAVE
   - Obligaciones pendientes
   - Plazos críticos (vencimientos, renovaciones, preaviso)
   - Importes y condiciones económicas
   - Restricciones (no competencia, exclusividad, cambio de control)
   - Cláusulas de change of control (si la adquisición las activa)

3. RED FLAGS
   - Litigios pendientes o contingencias
   - Incumplimientos regulatorios
   - Contratos con cláusulas abusivas o desequilibradas
   - Documentos ausentes que deberían estar en el data room
   - Inconsistencias entre documentos

4. CHECKLIST DE COMPLETITUD
   Verifica si el data room contiene:
   [ ] Escrituras de constitución y estatutos
   [ ] Actas de junta y consejo (últimos 3 años)
   [ ] Contratos materiales (top 10 por importe)
   [ ] Estados financieros auditados (últimos 3 ejercicios)
   [ ] Certificados de estar al corriente (AEAT, TGSS)
   [ ] Litigios activos y contingencias
   [ ] Licencias y permisos
   [ ] Contratos laborales de directivos
   [ ] Pólizas de seguro vigentes
   [ ] Propiedad intelectual (marcas, patentes, dominios)

Formato: informe estructurado con tabla resumen al inicio.
```

## Output esperado

- Tabla resumen: Documento, Tipo, Fecha, Relevancia, Red Flags
- Análisis detallado por documento con datos extraídos
- Lista de red flags priorizadas por severidad
- Checklist de completitud con documentos faltantes marcados

## Variaciones

- **KYC/AML:** Cambiar el enfoque a verificación de identidad, estructura accionarial, PEPs (Personas Expuestas Políticamente), sanciones y origen de fondos.
- **DD laboral:** Centrar en contratos laborales, convenio colectivo, litigios laborales, ERTEs, planes de igualdad y formación obligatoria.
- **DD fiscal:** Centrar en declaraciones fiscales, actas de inspección, precios de transferencia, bases imponibles negativas y contingencias tributarias.
- **Procesamiento por lotes:** Usar el prompt de clasificación primero para organizar el data room y luego aplicar prompts especializados por tipo de documento.
