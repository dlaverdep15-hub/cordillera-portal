FROM python:3.13-slim
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
WORKDIR /srv
COPY requirements.txt .
# pip no se necesita en ejecución y trae librerías empaquetadas con vulnerabilidades.
RUN pip install --no-cache-dir -r requirements.txt \
 && pip uninstall -y pip
COPY app ./app
RUN useradd --system --uid 10001 portal
USER 10001
EXPOSE 8080
HEALTHCHECK CMD ["python", "-c", "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8080/health')"]
# Un solo proceso: el contador de intentos fallidos vive en memoria.
CMD ["gunicorn", "--bind", "0.0.0.0:8080", "--workers", "1", "--threads", "8", "--worker-tmp-dir", "/dev/shm", "app.wsgi:application"]
