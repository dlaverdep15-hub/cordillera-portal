# Portal de carga de comprobantes

Extra de demostración: autentica a un usuario y sube un PDF al bucket de `cordillera-infra`. No es el software del proveedor del caso. Especificación en `openspec/`.

## Pruebas

```bash
pip install -r requirements.txt pytest
python -m pytest -q
```

## Despliegue

1. `cordillera-infra` aplicado, incluido el cambio de secretos del portal.
2. `PROJECT_ID=... python3 scripts/crear_usuario.py <usuario>` (pide la contraseña en la terminal).
3. Al fusionar en `main`, el pipeline publica la imagen e informa el digest.
4. PR en `cordillera-infra` cambiando `app_image`. El grupo reemplaza la VM.

## Límites conocidos

- Un usuario de demostración, sin recuperación de contraseña.
- El bloqueo por intentos vive en memoria y se reinicia con la VM.
- Declaración de IA: código y documentación generados con Claude; el autor debe revisarlos.
