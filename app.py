import streamlit as st
import pandas as pd
import plotly.express as px

# ----------------------
# CONFIG
# ----------------------
st.set_page_config(
    page_title="Dashboard Consulting – Suivi des demandes",
    layout="wide"
)

st.title("📊 Dashboard interne – Suivi des demandes")
st.caption("Prototype Data & Automatisation – Usage cabinet de conseil")

# ----------------------
# LOAD DATA
# ----------------------
@st.cache_data
def load_data():
    df = pd.read_csv("requests_dashboard.csv")
    df["date"] = pd.to_datetime(df["date"])
    return df

df = load_data()

# ----------------------
# SIDEBAR FILTERS
# ----------------------
st.sidebar.header("🔎 Filtres")

services = st.sidebar.multiselect(
    "Service",
    options=df["service"].unique(),
    default=df["service"].unique()
)

statuts = st.sidebar.multiselect(
    "Statut",
    options=df["statut"].unique(),
    default=df["statut"].unique()
)

date_range = st.sidebar.date_input(
    "Période",
    [df["date"].min(), df["date"].max()]
)

filtered_df = df[
    (df["service"].isin(services)) &
    (df["statut"].isin(statuts)) &
    (df["date"].between(pd.to_datetime(date_range[0]), pd.to_datetime(date_range[1])))
]

# ----------------------
# KPIs
# ----------------------
col1, col2, col3 = st.columns(3)

col1.metric("📌 Nombre de demandes", len(filtered_df))

treated = filtered_df[filtered_df["statut"] == "Traité"]
taux_traitement = round(len(treated) / len(filtered_df) * 100, 1) if len(filtered_df) > 0 else 0
col2.metric("✅ Taux de traitement (%)", taux_traitement)

delai_moyen = round(treated["duree_traitement"].mean(), 1) if len(treated) > 0 else 0
col3.metric("⏱️ Délai moyen (jours)", delai_moyen)

st.divider()

# ----------------------
# GRAPHIQUES
# ----------------------
col4, col5 = st.columns(2)

with col4:
    fig_time = px.line(
        filtered_df,
        x="date",
        y="duree_traitement",
        title="Évolution du délai de traitement"
    )
    st.plotly_chart(fig_time, use_container_width=True)

with col5:
    fig_type = px.bar(
        filtered_df,
        x="type_demande",
        title="Répartition par type de demande"
    )
    st.plotly_chart(fig_type, use_container_width=True)

st.divider()

# ----------------------
# TABLE + EXPORT
# ----------------------
st.subheader("📄 Détail des demandes")
st.dataframe(filtered_df, use_container_width=True)

st.download_button(
    "⬇️ Export CSV",
    data=filtered_df.to_csv(index=False),
    file_name="export_demandes.csv",
    mime="text/csv"
)
st.caption("©2025 Projet académique – Data Analytics & Automatisation | Streamlit réalisé par Amougou André Désiré Junior")
