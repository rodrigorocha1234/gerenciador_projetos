import streamlit as st
import pandas as pd
import plotly.express as px
from database import get_projetos, get_tarefas
from style import apply_custom_css

st.set_page_config(
    page_title="Gerenciador de Projetos",
    page_icon="📊",
    layout="wide"
)

apply_custom_css()

st.title("📊 Dashboard - Gerenciador de Projetos")
st.write("Bem-vindo ao seu gerenciador de projetos local.")

# Load Data
projetos_df = get_projetos()
tarefas_df = get_tarefas()

if projetos_df.empty:
    st.info("Nenhum projeto encontrado. Vá para a página de 'Projetos' para criar o seu primeiro projeto!")
else:
    # Key Metrics
    total_projetos = len(projetos_df)
    projetos_concluidos = len(projetos_df[projetos_df['status'] == 'Concluído'])
    
    total_tarefas = len(tarefas_df)
    tarefas_concluidas = len(tarefas_df[tarefas_df['status'] == 'Feito'])

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Total de Projetos", total_projetos)
    col2.metric("Projetos Concluídos", projetos_concluidos)
    col3.metric("Total de Tarefas", total_tarefas)
    col4.metric("Tarefas Concluídas", tarefas_concluidas)

    st.markdown("---")

    col_chart1, col_chart2 = st.columns(2)

    with col_chart1:
        st.subheader("Status dos Projetos")
        fig_projetos = px.pie(projetos_df, names='status', hole=0.3, color_discrete_sequence=px.colors.sequential.Teal)
        st.plotly_chart(fig_projetos, width='stretch')

    with col_chart2:
        if not tarefas_df.empty:
            st.subheader("Status das Tarefas")
            fig_tarefas = px.pie(tarefas_df, names='status', hole=0.3, color_discrete_sequence=px.colors.sequential.Plasma)
            st.plotly_chart(fig_tarefas, width='stretch')
        else:
            st.info("Nenhuma tarefa criada ainda.")

    st.markdown("---")
    st.subheader("Visão Geral Rápida")
    
    # Exibir ultimos projetos
    st.dataframe(
        projetos_df[['nome', 'status', 'data_inicio', 'data_fim']].head(5),
        width='stretch',
        hide_index=True
    )
