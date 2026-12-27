# Reglas para agentes y personas

Portal autenticado para cargar comprobantes PDF (extra de demostración).

Este repositorio usa **Spec-Driven Development con OpenSpec**. La especificación manda.

## Flujo obligatorio

1. Proponer: `openspec/changes/<cambio>/` con `proposal.md`, `specs/`, `design.md` y `tasks.md`.
2. Validar: `openspec validate --all --strict`.
3. Confirmar la especificación en un commit **antes** del código.
4. Implementar solo lo que piden las tareas y marcar cada una cuando se **verifique**.
5. Abrir un pull request. Nunca subir código directo a `main`.
6. Tras fusionar y comprobar, archivar con `openspec archive <cambio>`.

Si el código necesita algo que la especificación no dice, primero se cambia la especificación.

## Reglas del repositorio

- Toda ruta salvo /health y /login exige sesión autenticada.
- La aplicación nunca borra ni sobrescribe objetos.
- Sin secretos ni datos reales en el repositorio.
