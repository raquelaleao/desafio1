import pandas as pd

import plotly.express as px

import streamlit as st

st.set_page_config(page_title="Dashboard de Vacinação", layout="wide")

df = pd.read_csv("vacinacao_corrigido.csv")

st.title("Painel de Monitoramento da Vacinação")

df["date"] = pd.to_datetime(df["date"], errors="coerce")

df["location"] = df["location"].astype(str).str.strip().str.upper()

for col in ["total_vaccinations", "people_fully_vaccinated", "daily_vaccinations"]:
    df[col] = pd.to_numeric(df[col], errors="coerce")

df = df.dropna(subset=["date", "location"]).sort_values("date")

fig_linha = px.line(
    df.dropna(subset=["total_vaccinations"]),
    x="date",
    y="total_vaccinations",
    color="location",
    title="Total de Vacinações por Data e Localidade",
    labels={
        "date": "Data",
        "total_vaccinations": "Total de Vacinações",
        "location": "Localidade"})
st.plotly_chart(fig_linha, use_container_width=True)

paises_pizza = ["BRASIL", "INDIA", "UNITED STATES"]
df_pizza = (
    df[df["location"].isin(paises_pizza)]
    .dropna(subset=["people_fully_vaccinated"])
    .groupby("location", as_index=False)["people_fully_vaccinated"]
    .max())

fig_pizza = px.pie(
    df_pizza,
    names="location",
    values="people_fully_vaccinated",
    title="Pessoas Totalmente Vacinadas: Brasil, Índia e EUA",
    labels={
        "location": "País",
        "people_fully_vaccinated": "Pessoas Totalmente Vacinadas"})
st.plotly_chart(fig_pizza, use_container_width=True)

locais_hist = ["ASIA", "CHINA"]
df_hist = df[df["location"].isin(locais_hist)].dropna(subset=["daily_vaccinations"])

fig_hist = px.histogram(
    df_hist,
    x="daily_vaccinations",
    color="location",
    barmode="overlay",
    opacity=0.65,
    title="Distribuição das Vacinações Diárias: Ásia e China",
    labels={
        "daily_vaccinations": "Vacinações Diárias",
        "location": "Localidade"})
st.plotly_chart(fig_hist, use_container_width=True)

