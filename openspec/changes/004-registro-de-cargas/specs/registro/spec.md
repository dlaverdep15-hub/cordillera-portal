## ADDED Requirements

### Requirement: Registro de cada carga
La aplicación SHALL escribir en el log `cordillera-cargas` un registro por cada comprobante guardado con usuario, nombre original, objeto, tamaño y SHA-256, sin el contenido (N6).

#### Scenario: Carga correcta
- **WHEN** un usuario autenticado sube un PDF
- **THEN** el objeto conserva `subido_por` y `nombre_original` y existe un registro con esos datos

#### Scenario: Registro no disponible
- **WHEN** Cloud Logging falla después de guardar el archivo
- **THEN** el usuario ve que se guardó y el error queda en la salida del proceso
