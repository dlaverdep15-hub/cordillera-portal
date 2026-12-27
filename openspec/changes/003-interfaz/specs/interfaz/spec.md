## ADDED Requirements

### Requirement: Interfaz adaptable y accesible
Las pantallas de ingreso y carga SHALL verse sin desplazamiento horizontal desde 360 px, SHALL mostrar el foco de teclado y SHALL funcionar sin JavaScript ni recursos externos.

#### Scenario: Celular
- **WHEN** se abre el ingreso en una pantalla de 390 px
- **THEN** el formulario completo se usa sin desplazamiento horizontal

#### Scenario: Error de ingreso
- **WHEN** las credenciales son incorrectas
- **THEN** el mensaje aparece junto al formulario y se anuncia como alerta

### Requirement: Ilustración completa en celular
La ilustración del ingreso SHALL mostrarse sin recortes entre 360 y 820 px de ancho.

#### Scenario: Celular ancho
- **WHEN** se abre el ingreso a 500 px
- **THEN** se ven las cimas y el sol completos
