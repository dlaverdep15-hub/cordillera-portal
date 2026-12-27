## Context

El caso no exige una aplicación. Este portal es un extra para demostrar el recorrido completo: autenticarse, subir un PDF y verlo en el bucket. No representa el software del proveedor, que no admite contenedores.

## Goals / Non-Goals

**Goals:** demostrar el recorrido con el menor número de piezas.

**Non-Goals:** Registro de usuarios, recuperación de contraseña, edición o borrado de comprobantes.

## Decisions

- **Flask con plantillas del servidor.** Menos piezas que un frontend separado.
- **Subida por la API de Cloud Storage.** `/app-pipe` es de solo lectura porque FUSE no escribe en buckets con retención.
- **Usuario y hash en Secret Manager.** Alternativa descartada: IAP, que requiere configurar consentimiento OAuth.
- **PR manual hacia infraestructura.** Automatizarlo exigiría un token de larga duración entre repositorios.

## Risks / Trade-offs

- Depende de dar a la identidad del servidor acceso a los secretos del portal: requiere un cambio OpenSpec en `cordillera-infra`.
- Certificado autofirmado: el navegador advertirá.
