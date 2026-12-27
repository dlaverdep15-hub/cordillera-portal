## ADDED Requirements

### Requirement: Rutas protegidas
Toda ruta salvo `/health` y `/login` MUST exigir una sesión autenticada.

#### Scenario: Acceso anónimo
- **WHEN** alguien sin sesión pide la página de carga
- **THEN** se le redirige a `/login`

### Requirement: Credenciales seguras
Las contraseñas MUST guardarse solo como hash y leerse de Secret Manager, y la cookie de sesión MUST ser `Secure`, `HttpOnly` y `SameSite`.

#### Scenario: Intentos fallidos
- **WHEN** hay 5 intentos fallidos seguidos del mismo origen
- **THEN** se bloquean nuevos intentos durante 5 minutos
