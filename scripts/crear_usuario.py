#!/usr/bin/env python3
"""Crea el usuario del portal y la llave de sesión en Secret Manager.

La contraseña se pide en la terminal y solo se guarda su hash.
Uso: PROJECT_ID=... python3 scripts/crear_usuario.py <usuario>
"""

import getpass
import json
import os
import secrets
import subprocess
import sys

from werkzeug.security import generate_password_hash


def add_version(name, value):
    subprocess.run(
        [
            "gcloud",
            "secrets",
            "versions",
            "add",
            name,
            "--project",
            os.environ["PROJECT_ID"],
            "--data-file=-",
        ],
        input=value.encode(),
        check=True,
    )


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    password = getpass.getpass("Contraseña (mínimo 12 caracteres): ")
    if len(password) < 12 or password != getpass.getpass("Repítela: "):
        sys.exit("Contraseña corta o no coincide.")
    add_version(
        "cp-portal-users", json.dumps({sys.argv[1]: generate_password_hash(password)})
    )
    add_version("cp-portal-session-key", secrets.token_urlsafe(48))


if __name__ == "__main__":
    main()
