"""Arranque en la VM: lee la configuración de Secret Manager con la identidad del servidor."""

import json
import os

import google.auth
from google.cloud import secretmanager, storage

from app import create_app


def _secret(client, project, name):
    path = f"projects/{project}/secrets/{name}/versions/latest"
    return client.access_secret_version(name=path).payload.data.decode()


def build():
    _, project = google.auth.default()
    client = secretmanager.SecretManagerServiceClient()
    return create_app(
        users=json.loads(_secret(client, project, "cp-portal-users")),
        session_key=_secret(client, project, "cp-portal-session-key"),
        bucket=storage.Client(project=project).bucket(os.environ["RECEIPTS_BUCKET"]),
    )


application = build()
