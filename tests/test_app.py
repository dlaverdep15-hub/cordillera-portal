import io
import re

import pytest
from werkzeug.security import generate_password_hash

from app import create_app

PASSWORD = "solo-para-pruebas"


class FakeBlob:
    def __init__(self, store, name):
        self.store, self.name, self.metadata = store, name, None

    def upload_from_string(self, data, content_type, if_generation_match):
        assert if_generation_match == 0
        assert self.name not in self.store
        self.store[self.name] = data


class FakeBucket:
    def __init__(self):
        self.objects = {}

    def blob(self, name):
        return FakeBlob(self.objects, name)


@pytest.fixture
def bucket():
    return FakeBucket()


@pytest.fixture
def client(bucket):
    app = create_app(
        {"ana": generate_password_hash(PASSWORD)},
        "llave-de-prueba",
        bucket,
        secure_cookie=False,
    )
    return app.test_client()


def csrf(client, path="/login"):
    return re.search(
        r'name="csrf" value="([^"]+)"', client.get(path).get_data(as_text=True)
    ).group(1)


def login(client, password=PASSWORD):
    return client.post(
        "/login", data={"usuario": "ana", "clave": password, "csrf": csrf(client)}
    )


def upload(client, content, token=None):
    token = token or csrf(client, "/")
    return client.post(
        "/",
        data={"csrf": token, "archivo": (io.BytesIO(content), "a.pdf")},
        content_type="multipart/form-data",
    )


def test_health_es_publico(client):
    assert client.get("/health").status_code == 200


def test_anonimo_va_a_login(client):
    assert client.get("/").headers["Location"].endswith("/login")


def test_bloqueo_tras_cinco_fallos(client):
    for _ in range(5):
        assert login(client, "mala").status_code == 401
    assert login(client).status_code == 429


def test_mismo_archivo_crea_dos_objetos(client, bucket):
    login(client)
    assert upload(client, b"%PDF-1.7 x").status_code == 200
    assert upload(client, b"%PDF-1.7 x").status_code == 200
    assert len(bucket.objects) == 2


def test_rechaza_no_pdf(client, bucket):
    login(client)
    assert upload(client, b"MZ\x90\x00").status_code == 400
    assert not bucket.objects


def test_rechaza_grande(client, bucket):
    login(client)
    assert upload(client, b"%PDF-" + b"0" * (10 * 1024 * 1024)).status_code == 413
    assert not bucket.objects


def test_sin_csrf(client, bucket):
    login(client)
    assert upload(client, b"%PDF-1.7", token="otro").status_code == 400
    assert not bucket.objects


def test_cada_carga_deja_registro_con_usuario_y_nombre(bucket):
    records = []
    app = create_app(
        {"ana": generate_password_hash(PASSWORD)},
        "llave-de-prueba",
        bucket,
        secure_cookie=False,
        record_upload=records.append,
    )
    client = app.test_client()
    login(client)
    assert upload(client, b"%PDF-1.7 prueba").status_code == 200
    entry = records[0]
    assert (entry["usuario"], entry["nombre_original"]) == ("ana", "a.pdf")
    assert len(entry["sha256"]) == 64 and entry["objeto"].endswith(".pdf")


def test_si_el_registro_falla_la_carga_se_confirma(bucket):
    def broken(_):
        raise RuntimeError("sin logging")

    app = create_app(
        {"ana": generate_password_hash(PASSWORD)},
        "llave-de-prueba",
        bucket,
        secure_cookie=False,
        record_upload=broken,
    )
    client = app.test_client()
    login(client)
    assert upload(client, b"%PDF-1.7 prueba").status_code == 200
    assert len(bucket.objects) == 1
