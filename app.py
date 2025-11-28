import streamlit as st
import pandas as pd
import altair as alt

st.set_page_config(page_title="Análisis de La Liga", layout="wide")

st.title("⚽ Análisis Dinámico de Equipos – La Liga Española")

# ---------- CARGAR DATA ----------
st.sidebar.header("Opciones de filtrado")
df = pd.read_csv("datos.csv")  # <-- tu archivo CSV local

# Convertir Año a número por si viene como texto
df["Año"] = pd.to_numeric(df["Año"], errors="coerce")

# ---------- FILTROS DINÁMICOS ----------
años = sorted(df["Año"].unique())
equipos = sorted(df["Equipo"].unique())

filtro_año = st.sidebar.multiselect("Filtrar por año", años, default=años)
filtro_equipo = st.sidebar.multiselect("Filtrar por equipo", equipos, default=equipos)

df_filtrado = df[df["Año"].isin(filtro_año) & df["Equipo"].isin(filtro_equipo)]

# ---------- MOSTRAR DATA ----------
st.subheader("📄 Datos filtrados")
st.dataframe(df_filtrado, use_container_width=True)

# ---------- GRAFICA 1: Goles por equipo (barras) ----------
st.subheader("📊 Comparación de goles por equipo (años seleccionados)")

graf_barras = (
    alt.Chart(df_filtrado)
    .mark_bar()
    .encode(
        x=alt.X("Equipo:N", title="Equipo", sort="-y"),
        y=alt.Y("Goles:Q", title="Goles"),
        color="Año:N",
        tooltip=["Equipo", "Goles", "Año"]
    )
    .properties(height=400)
)

st.altair_chart(graf_barras, use_container_width=True)

# ---------- GRAFICA 2: Evolución de un equipo ----------
st.subheader("📈 Evolución de goles por equipo a través de los años")

equipo_seleccion = st.selectbox("Selecciona un equipo para ver la evolución", equipos)

df_equipo = df[df["Equipo"] == equipo_seleccion]

graf_lineas = (
    alt.Chart(df_equipo)
    .mark_line(point=True)
    .encode(
        x=alt.X("Año:O", title="Año"),
        y=alt.Y("Goles:Q", title="Goles"),
        color=alt.value("#1f77b4"),
        tooltip=["Año", "Goles"]
    )
    .properties(height=400)
)

st.altair_chart(graf_lineas, use_container_width=True)

# ---------- RESUMEN ----------
st.subheader("📌 Resumen rápido")

col1, col2, col3 = st.columns(3)

col1.metric("📍 Total de registros", len(df_filtrado))
col2.metric("⚽ Goles totales", int(df_filtrado["Goles"].sum()))
col3.metric("📘 Años analizados", len(filtro_año))
