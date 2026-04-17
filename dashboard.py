
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

st.set_page_config(page_title="NLP Discurso Presidencial", layout="wide")
st.title("Dashboard NLP — Discurso Presidencial")

# Cargar datos
@st.cache_data
def load_data():
    data = {}
    for f in Path('outputs').glob('*.csv'):
        data[f.stem] = pd.read_csv(f)
    return data

data = load_data()

tab1, tab2, tab3, tab4, tab5 = st.tabs(["Resumen", "Claims", "Compromisos", "Emociones", "Entidades"])

with tab1:
    st.header("Estadísticas del Discurso")
    if 'kast_analisis_completo' in data:
        df = data['kast_analisis_completo']
        col1, col2, col3 = st.columns(3)
        col1.metric("Oraciones", len(df))
        col2.metric("Sentimiento promedio", f"{df['sent_score'].mean():.3f}" if 'sent_score' in df else "N/A")
        col3.metric("Emoción dominante", df['emotion'].mode()[0] if 'emotion' in df else "N/A")

with tab2:
    st.header("Claims Verificables")
    if 'kast_claims' in data:
        df_c = data['kast_claims']
        st.dataframe(df_c[['claim_conf','claim_type','text']].sort_values('claim_conf', ascending=False), use_container_width=True)

with tab3:
    st.header("Compromisos")
    if 'kast_compromisos' in data:
        for _, r in data['kast_compromisos'].iterrows():
            st.markdown(f"• {r['text'][:200]}")

with tab4:
    st.header("Perfil Emocional")
    if 'kast_analisis_completo' in data:
        df = data['kast_analisis_completo']
        if 'emotion' in df:
            fig = px.pie(df, names='emotion', title='Distribución de emociones')
            st.plotly_chart(fig, use_container_width=True)

with tab5:
    st.header("Entidades")
    if 'kast_entidades' in data:
        fig = px.bar(data['kast_entidades']['entity'].value_counts().head(20),
                     orientation='h', title='Top 20 entidades')
        st.plotly_chart(fig, use_container_width=True)

st.sidebar.info("Ejecuta con: streamlit run dashboard.py")
