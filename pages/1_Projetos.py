import streamlit as st
import pandas as pd
from datetime import datetime
from database import add_projeto, get_projetos, update_projeto, delete_projeto
from style import apply_custom_css

st.set_page_config(page_title="Projetos", page_icon="📁", layout="wide")
apply_custom_css()

st.title("📁 Gerenciamento de Projetos")

if 'toast_message' in st.session_state:
    st.toast(st.session_state['toast_message'])
    del st.session_state['toast_message']

# Opções de Status
STATUS_OPCOES = ["Não Iniciado", "Em Andamento", "Concluído"]

# Tabs para Navegação
tab1, tab2 = st.tabs(["Lista de Projetos", "Adicionar Novo Projeto"])

with tab1:
    st.subheader("Projetos Existentes")
    projetos_df = get_projetos()
    
    if projetos_df.empty:
        st.info("Nenhum projeto cadastrado.")
    else:
        # Loop para mostrar os projetos num layout mais legível
        for index, row in projetos_df.iterrows():
            with st.expander(f"{row['nome']} - {row['status']}"):
                st.write(f"**Descrição:** {row['descricao']}")
                st.write(f"**Início:** {row['data_inicio']} | **Fim:** {row['data_fim']}")
                
                col1, col2 = st.columns([1, 10])
                with col1:
                    if st.button("Excluir", key=f"del_{row['id']}", help="Excluir Projeto e suas Tarefas"):
                        delete_projeto(row['id'])
                        st.session_state['toast_message'] = "Projeto excluído com sucesso!"
                        st.rerun()
                
                # Seção para Atualizar (Opcional, em um sub-expander)
                with st.expander("Editar Projeto"):
                    with st.form(f"edit_form_{row['id']}"):
                        edit_nome = st.text_input("Nome", value=row['nome'])
                        edit_desc = st.text_area("Descrição", value=row['descricao'])
                        
                        try:
                            idx_status = STATUS_OPCOES.index(row['status'])
                        except ValueError:
                            idx_status = 0
                        edit_status = st.selectbox("Status", STATUS_OPCOES, index=idx_status)
                        
                        # Parsing datas
                        try:
                            d_inicio = datetime.strptime(row['data_inicio'], '%Y-%m-%d').date() if row['data_inicio'] else datetime.now().date()
                        except:
                            d_inicio = datetime.now().date()
                        
                        try:
                            d_fim = datetime.strptime(row['data_fim'], '%Y-%m-%d').date() if row['data_fim'] else datetime.now().date()
                        except:
                            d_fim = datetime.now().date()

                        edit_inicio = st.date_input("Data de Início", value=d_inicio)
                        edit_fim = st.date_input("Data de Fim", value=d_fim)
                        
                        submit_edit = st.form_submit_button("Salvar Alterações")
                        if submit_edit:
                            update_projeto(row['id'], edit_nome, edit_desc, edit_status, edit_inicio, edit_fim)
                            st.session_state['toast_message'] = "Projeto atualizado com sucesso!"
                            st.rerun()

with tab2:
    st.subheader("Criar Novo Projeto")
    with st.form("add_project_form", clear_on_submit=True):
        nome = st.text_input("Nome do Projeto", max_chars=100)
        descricao = st.text_area("Descrição")
        status = st.selectbox("Status", STATUS_OPCOES)
        
        col_date1, col_date2 = st.columns(2)
        with col_date1:
            data_inicio = st.date_input("Data de Início")
        with col_date2:
            data_fim = st.date_input("Data de Término (Prevista)")
            
        submit = st.form_submit_button("Criar Projeto")
        
        if submit:
            if nome.strip() == "":
                st.error("O nome do projeto é obrigatório.")
            else:
                add_projeto(nome, descricao, status, data_inicio, data_fim)
                st.session_state['toast_message'] = "Projeto criado com sucesso!"
                st.rerun()
