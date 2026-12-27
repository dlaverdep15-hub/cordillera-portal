## Why

El caso no exige una aplicación. Este portal es un extra para demostrar el recorrido completo: autenticarse, subir un PDF y verlo en el bucket. No representa el software del proveedor, que no admite contenedores.

## What Changes

- Inicio de sesión y sesión segura.
- Carga de PDF hacia el bucket de comprobantes.
- Imagen Docker publicada por digest y despliegue mediante PR en `cordillera-infra`.

Fuera de alcance: Registro de usuarios, recuperación de contraseña, edición o borrado de comprobantes.

## Capabilities

### New Capabilities
- `autenticacion`: acceso solo para usuarios autenticados.
- `carga-comprobantes`: carga de PDF sin sobrescritura.
- `entrega-aplicacion`: construcción y publicación de la imagen.

### Modified Capabilities

Ninguna.

## Impact

Repositorio `cordillera-portal`.
