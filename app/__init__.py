"""Portal de carga de comprobantes (extra de demostración)."""

import hashlib
import hmac
import secrets
import time
import uuid
from collections import defaultdict
from datetime import datetime, timedelta, timezone

from flask import Flask, abort, redirect, render_template, request, session, url_for
from werkzeug.security import check_password_hash, generate_password_hash

MAX_PDF_BYTES = 10 * 1024 * 1024
MAX_ATTEMPTS = 5
BLOCK_SECONDS = 300
_DUMMY_HASH = generate_password_hash(secrets.token_hex(16))


def create_app(users, session_key, bucket, secure_cookie=True, record_upload=None):
    """users: {usuario: hash}; bucket: objeto con la interfaz de google.cloud.storage.Bucket."""
    app = Flask(__name__)
    app.config.update(
        SECRET_KEY=session_key,
        SESSION_COOKIE_SECURE=secure_cookie,
        SESSION_COOKIE_HTTPONLY=True,
        SESSION_COOKIE_SAMESITE="Strict",
        PERMANENT_SESSION_LIFETIME=timedelta(minutes=30),
        MAX_CONTENT_LENGTH=MAX_PDF_BYTES + 64 * 1024,
    )
    failures = defaultdict(list)

    def client_ip():
        # El balanceador añade "<ip-cliente>, <ip-balanceador>" al final de X-Forwarded-For.
        hops = [
            h.strip()
            for h in request.headers.get("X-Forwarded-For", "").split(",")
            if h.strip()
        ]
        return hops[-2] if len(hops) >= 2 else request.remote_addr

    def csrf_token():
        return session.setdefault("csrf", secrets.token_urlsafe(32))

    app.jinja_env.globals["csrf_token"] = csrf_token

    @app.before_request
    def protect():
        if request.endpoint == "health":
            return None
        if request.method == "POST":
            sent = request.form.get("csrf", "")
            if not sent or not hmac.compare_digest(sent, session.get("csrf", "")):
                abort(400, "Token CSRF inválido")
        if request.endpoint != "login" and "user" not in session:
            return redirect(url_for("login"))
        return None

    @app.after_request
    def headers(response):
        response.headers["Content-Security-Policy"] = (
            "default-src 'self'; style-src 'self' 'unsafe-inline'"
        )
        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["X-Frame-Options"] = "DENY"
        response.headers["Strict-Transport-Security"] = "max-age=31536000"
        return response

    @app.get("/health")
    def health():
        return {"status": "ok"}

    @app.route("/login", methods=["GET", "POST"])
    def login():
        if request.method == "GET":
            return render_template("login.html")
        ip, now = client_ip(), time.monotonic()
        failures[ip] = [t for t in failures[ip] if now - t < BLOCK_SECONDS]
        if len(failures[ip]) >= MAX_ATTEMPTS:
            return render_template(
                "login.html", error="Demasiados intentos. Espera 5 minutos."
            ), 429
        user = request.form.get("usuario", "")
        valid = check_password_hash(
            users.get(user, _DUMMY_HASH), request.form.get("clave", "")
        )
        if not (valid and user in users):
            failures[ip].append(now)
            return render_template(
                "login.html", error="Usuario o contraseña incorrectos."
            ), 401
        failures.pop(ip, None)
        session.clear()
        session.permanent = True
        session["user"] = user
        return redirect(url_for("upload"))

    @app.post("/logout")
    def logout():
        session.clear()
        return redirect(url_for("login"))

    @app.route("/", methods=["GET", "POST"])
    def upload():
        if request.method == "GET":
            return render_template("upload.html")
        file = request.files.get("archivo")
        data = file.read(MAX_PDF_BYTES + 1) if file else b""
        if len(data) > MAX_PDF_BYTES:
            return render_template("upload.html", error="El archivo supera 10 MB."), 413
        if not data.startswith(b"%PDF-"):
            return render_template(
                "upload.html", error="Solo se aceptan archivos PDF."
            ), 400
        name = f"comprobantes/{datetime.now(timezone.utc):%Y/%m}/{uuid.uuid4()}.pdf"
        blob = bucket.blob(name)
        original = file.filename.replace("\\", "/").rsplit("/", 1)[-1][:200]
        blob.metadata = {"subido_por": session["user"], "nombre_original": original}
        blob.upload_from_string(
            data, content_type="application/pdf", if_generation_match=0
        )
        entry = (
            {
                "evento": "comprobante_cargado",
                "usuario": session["user"],
                "nombre_original": original,
                "objeto": f"{getattr(bucket, 'name', '')}/{name}",
                "bytes": len(data),
                "sha256": hashlib.sha256(data).hexdigest(),
            }
        )
        if record_upload:
            try:
                record_upload(entry)
            except Exception:
                # El comprobante ya es inmutable: no se le puede decir al usuario que falló.
                app.logger.exception("No se pudo registrar la carga de %s", name)
        return render_template("upload.html", saved=name)

    return app
