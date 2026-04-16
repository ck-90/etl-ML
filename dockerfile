FROM python:3.11-slim

WORKDIR /app

# Instalar dependencias
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copiar el script y el CSV
COPY etl-proceso.py .
COPY datos_sucios.csv .

# Ejecutar el ETL
CMD ["python", "etl-proceso"]