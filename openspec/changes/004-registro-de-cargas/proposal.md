## Why
La auditoría de GCP solo ve la cuenta de la VM: no dice qué usuario cargó ni con qué nombre.

## What Changes
- Cada carga deja un registro en Cloud Logging y el nombre original queda como metadato.

## Capabilities
### New Capabilities
- `registro`: rastro de cargas por usuario.
