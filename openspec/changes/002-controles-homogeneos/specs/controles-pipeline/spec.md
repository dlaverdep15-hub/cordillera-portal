## ADDED Requirements

### Requirement: Escaneo de seguridad homogéneo
El pipeline SHALL ejecutar Checkov, Trivy, KICS y Gitleaks sobre el historial completo en cada pull request, y MUST fallar ante un hallazgo alto o un secreto.

#### Scenario: Secreto en el historial
- **WHEN** un commit contiene una credencial
- **THEN** el pipeline falla

### Requirement: Calidad de Python
El pipeline SHALL revisar lint y formato del código Python y MUST fallar si no cumple.

#### Scenario: Código sin formato
- **WHEN** un archivo no cumple el formato
- **THEN** el pipeline falla

### Requirement: Imagen sin vulnerabilidades corregibles
El pipeline SHALL escanear la imagen construida y MUST fallar ante una vulnerabilidad alta o crítica que ya tenga corrección.

#### Scenario: Paquete vulnerable
- **WHEN** la imagen incluye un paquete con corrección disponible
- **THEN** la imagen no se publica
