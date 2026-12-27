## ADDED Requirements

### Requirement: Imagen verificable
El pipeline SHALL probar, escanear y publicar la imagen identificada por digest, autenticándose por OIDC.

#### Scenario: Pruebas fallidas
- **WHEN** una prueba falla
- **THEN** no se publica imagen

### Requirement: Despliegue revisado
El despliegue MUST hacerse con un PR en `cordillera-infra` que cambie `app_image`.

#### Scenario: Nueva versión
- **WHEN** se publica una imagen
- **THEN** el pipeline informa el digest y una persona abre el PR
