## ADDED Requirements

### Requirement: Solo PDF acotados
El portal SHALL aceptar únicamente PDF de máximo 10 MB, validando el contenido y no solo la extensión.

#### Scenario: Archivo disfrazado
- **WHEN** se sube un ejecutable renombrado a `.pdf`
- **THEN** se rechaza con HTTP 400

### Requirement: Sin sobrescritura
Cada carga MUST crear un objeto nuevo con la precondición `ifGenerationMatch=0`.

#### Scenario: Mismo nombre dos veces
- **WHEN** se sube dos veces un archivo con igual nombre
- **THEN** quedan dos objetos distintos

### Requirement: Protección CSRF
El formulario de carga MUST validar un token CSRF.

#### Scenario: Petición de otro sitio
- **WHEN** llega una carga sin token válido
- **THEN** se rechaza con HTTP 400
