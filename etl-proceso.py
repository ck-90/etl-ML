import pandas as pd
import re
import streamlit as st

# =========================
# 1. EXTRACCIÓN
# =========================
df = pd.read_csv("datos_sucios.csv")

# =========================
# 2. LIMPIEZA
# =========================
df['nombre'] = df['nombre'].fillna('Desconocido')
df['nombre'] = df['nombre'].replace('', 'Desconocido')

df['edad'] = pd.to_numeric(df['edad'], errors='coerce')
df['edad'] = df['edad'].fillna(df['edad'].mean())

def correo_valido(correo):
    if pd.isna(correo): return False
    return re.match(r"[^@]+@[^@]+\.[^@]+", correo)

df['correo'] = df['correo'].apply(lambda x: x if correo_valido(x) else 'correo_invalido')

df['salario'] = pd.to_numeric(df['salario'], errors='coerce')
df['salario'] = df['salario'].fillna(df['salario'].median())

df['fecha_registro'] = pd.to_datetime(df['fecha_registro'], errors='coerce')
df['fecha_registro'] = df['fecha_registro'].fillna(pd.Timestamp.today())

# =========================
# 3. CARGA + WEB
# =========================
df.to_csv("datos_limpios.csv", index=False)

st.title("📊 Resultados del ETL")

st.subheader("Datos limpios")
st.dataframe(df)

