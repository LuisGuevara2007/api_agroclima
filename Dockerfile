
# Imagen oficial de Python
FROM python:3.11-slim

# Directorio interno del contenedor
WORKDIR /app

# Configuración de Python
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Copiar dependencias
COPY requirements.txt .

# Instalar librerías
RUN pip install --no-cache-dir -r requirements.txt

# Copiar archivos del proyecto
COPY . .

# Puerto de referencia
EXPOSE 5000

# Ejecutar Flask mediante Gunicorn
CMD ["sh", "-c", "gunicorn --bind 0.0.0.0:${PORT:-5000} --workers 2 app:servidor_web"]
