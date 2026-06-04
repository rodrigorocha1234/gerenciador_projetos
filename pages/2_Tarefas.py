import streamlit as st
import pandas as pd
from datetime import datetime
from database import add_tarefa, get_tarefas, get_projetos, update_tarefa, delete_tarefa
from style import apply_custom_css

st.set_page_config(page_title="Tarefas", page_icon="📋", layout="wide")
apply_custom_css()

st.title("📋 Gerenciamento de Tarefas")

if 'toast_message' in st.session_state:
    st.toast(st.session_state['toast_message'])
    del st.session_state['toast_message']

# Load Projetos para o Selectbox
projetos_df = get_projetos()

if projetos_df.empty:
    st.warning("Você precisa criar um projeto antes de poder adicionar tarefas.")
    st.stop()

# Criar dicionário para mapear ID -> Nome do Projeto
projetos_dict = dict(zip(projetos_df.id, projetos_df.nome))

STATUS_OPCOES = ["A Fazer", "Fazendo", "Feito"]

tab1, tab2 = st.tabs(["Lista de Tarefas", "Adicionar Nova Tarefa"])

with tab1:
    st.subheader("Tarefas Existentes")
    
    # Filtro opcional por projeto
    projeto_selecionado_filtro = st.selectbox("Filtrar por Projeto", ["Todos"] + list(projetos_dict.values()))
    
    tarefas_df = get_tarefas()
    
    if tarefas_df.empty:
        st.info("Nenhuma tarefa cadastrada.")
    else:
        # Aplicar filtro
        if projeto_selecionado_filtro != "Todos":
            # Pegar o ID do projeto selecionado
            proj_id_filtro = [k for k, v in projetos_dict.items() if v == projeto_selecionado_filtro][0]
            tarefas_df = tarefas_df[tarefas_df['projeto_id'] == proj_id_filtro]
            
        if tarefas_df.empty:
            st.info("Nenhuma tarefa para este projeto.")
        else:
            for index, row in tarefas_df.iterrows():
                nome_projeto = projetos_dict.get(row['projeto_id'], "Projeto Desconhecido")
                with st.expander(f"[{nome_projeto}] {row['titulo']} - {row['status']}"):
                    st.write(f"**Descrição:** {row['descricao']}")
                    st.write(f"**Responsável:** {row['responsavel']} | **Vencimento:** {row['data_vencimento']}")
                    
                    col1, col2 = st.columns([1, 10])
                    with col1:
                        if st.button("Excluir", key=f"del_t_{row['id']}"):
                            delete_tarefa(row['id'])
                            st.session_state['toast_message'] = "Tarefa excluída com sucesso!"
                            st.rerun()
                            
                    with st.expander("Editar Tarefa"):
                        with st.form(f"edit_tarefa_form_{row['id']}"):
                            edit_titulo = st.text_input("Título", value=row['titulo'])
                            edit_desc = st.text_area("Descrição", value=row['descricao'])
                            
                            try:
                                idx_status = STATUS_OPCOES.index(row['status'])
                            except ValueError:
                                idx_status = 0
                            edit_status = st.selectbox("Status", STATUS_OPCOES, index=idx_status)
                            edit_resp = st.text_input("Responsável", value=row['responsavel'])
                            
                            try:
                                d_venc = datetime.strptime(row['data_vencimento'], '%Y-%m-%d').date() if row['data_vencimento'] else datetime.now().date()
                            except:
                                d_venc = datetime.now().date()
                            edit_venc = st.date_input("Data de Vencimento", value=d_venc)
                            
                            submit_edit = st.form_submit_button("Salvar")
                            if submit_edit:
                                update_tarefa(row['id'], edit_titulo, edit_desc, edit_status, edit_resp, edit_venc)
                                st.session_state['toast_message'] = "Tarefa atualizada com sucesso!"
                                st.rerun()

with tab2:
    st.subheader("Criar Nova Tarefa")
    with st.form("add_task_form", clear_on_submit=True):
        # Selecionar projeto
        projeto_nome = st.selectbox("Projeto", list(projetos_dict.values()))
        
        titulo = st.text_input("Título da Tarefa")
        descricao = st.text_area("Descrição")
        status = st.selectbox("Status", STATUS_OPCOES)
        responsavel = st.text_input("Responsável")
        data_vencimento = st.date_input("Data de Vencimento")
        
        submit = st.form_submit_button("Adicionar Tarefa")
        
        if submit:
            if titulo.strip() == "":
                st.error("O título da tarefa é obrigatório.")
            else:
                projeto_id = [k for k, v in projetos_dict.items() if v == projeto_nome][0]
                add_tarefa(projeto_id, titulo, descricao, status, responsavel, data_vencimento)
                st.session_state['toast_message'] = "Tarefa criada com sucesso!"
                st.rerun()
