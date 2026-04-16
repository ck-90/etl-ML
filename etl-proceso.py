import pandas as pd
import re

# =========================
# 1. EXTRACCIÓN (Extract)
# =========================
df = pd.read_csv("datos_sucios.csv")

print("=== DATOS ORIGINALES ===")
print(df)

# =========================
# 2. LIMPIEZA (Transform)
# =========================
df['nombre'] = df['nombre'].fillna('Desconocido')
df['nombre'] = df['nombre'].replace('', 'Desconocido')

df['edad'] = pd.to_numeric(df['edad'], errors='coerce')
df['edad'] = df['edad'].fillna(df['edad'].mean())

def correo_valido(correo):
    if pd.isna(correo):
        return False
    return re.match(r"[^@]+@[^@]+\.[^@]+", correo)

df['correo'] = df['correo'].apply(lambda x: x if correo_valido(x) else 'correo_invalido')

df['salario'] = pd.to_numeric(df['salario'], errors='coerce')
df['salario'] = df['salario'].fillna(df['salario'].median())

df['fecha_registro'] = pd.to_datetime(df['fecha_registro'], errors='coerce')
df['fecha_registro'] = df['fecha_registro'].fillna(pd.Timestamp.today())

print("\n=== DATOS LIMPIOS ===")
print(df)

# =========================
# 3. CARGA (Load)
# =========================
df.to_csv("output/datos_limpios.csv", index=False)

# Generar HTML para visualizar en Nginx
html_content = f"""
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>Resultados ETL</title>
    <style>
        body {{ font-family: Arial, sans-serif; margin: 20px; background: #f5f5f5; }}
        .container {{ max-width: 1200px; margin: auto; background: white; padding: 20px; border-radius: 10px; }}
        h1 {{ color: #333; }}
        table {{ border-collapse: collapse; width: 100%; margin-top: 20px; }}
        th, td {{ border: 1px solid #ddd; padding: 8px; text-align: left; }}
        th {{ background-color: #4CAF50; color: white; }}
        tr:nth-child(even) {{ background-color: #f2f2f2; }}
    </style>
</head>
<body>
    <div class="container">
        <h1> Resultados del Proceso ETL</h1>
        {df.to_html(index=False)}
    </div>
</body>
</html>
"""

with open("output/index.html", "w", encoding="utf-8") as f:
    f.write(html_content)

print("\n✅ Archivos generados: output/datos_limpios.csv y output/index.html")