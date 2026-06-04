import sqlite3
import pandas as pd

DB_NAME = "gerenciador.db"

def get_connection():
    return sqlite3.connect(DB_NAME)

def create_tables():
    conn = get_connection()
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS projetos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            descricao TEXT,
            status TEXT NOT NULL,
            data_inicio DATE,
            data_fim DATE
        )
    ''')
    c.execute('''
        CREATE TABLE IF NOT EXISTS tarefas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            projeto_id INTEGER NOT NULL,
            titulo TEXT NOT NULL,
            descricao TEXT,
            status TEXT NOT NULL,
            responsavel TEXT,
            data_vencimento DATE,
            FOREIGN KEY (projeto_id) REFERENCES projetos (id) ON DELETE CASCADE
        )
    ''')
    conn.commit()
    conn.close()

# --- PROJETOS CRUD ---

def add_projeto(nome, descricao, status, data_inicio, data_fim):
    conn = get_connection()
    c = conn.cursor()
    c.execute('INSERT INTO projetos (nome, descricao, status, data_inicio, data_fim) VALUES (?, ?, ?, ?, ?)',
              (nome, descricao, status, data_inicio, data_fim))
    conn.commit()
    conn.close()

def get_projetos():
    conn = get_connection()
    df = pd.read_sql_query("SELECT * FROM projetos", conn)
    conn.close()
    return df

def update_projeto(projeto_id, nome, descricao, status, data_inicio, data_fim):
    conn = get_connection()
    c = conn.cursor()
    c.execute('''
        UPDATE projetos 
        SET nome=?, descricao=?, status=?, data_inicio=?, data_fim=?
        WHERE id=?
    ''', (nome, descricao, status, data_inicio, data_fim, projeto_id))
    conn.commit()
    conn.close()

def delete_projeto(projeto_id):
    conn = get_connection()
    # Ativar chaves estrangeiras para ON DELETE CASCADE funcionar
    conn.execute("PRAGMA foreign_keys = ON")
    c = conn.cursor()
    c.execute('DELETE FROM projetos WHERE id=?', (projeto_id,))
    conn.commit()
    conn.close()

# --- TAREFAS CRUD ---

def add_tarefa(projeto_id, titulo, descricao, status, responsavel, data_vencimento):
    conn = get_connection()
    c = conn.cursor()
    c.execute('''
        INSERT INTO tarefas (projeto_id, titulo, descricao, status, responsavel, data_vencimento) 
        VALUES (?, ?, ?, ?, ?, ?)
    ''', (projeto_id, titulo, descricao, status, responsavel, data_vencimento))
    conn.commit()
    conn.close()

def get_tarefas():
    conn = get_connection()
    df = pd.read_sql_query("SELECT * FROM tarefas", conn)
    conn.close()
    return df

def get_tarefas_por_projeto(projeto_id):
    conn = get_connection()
    df = pd.read_sql_query("SELECT * FROM tarefas WHERE projeto_id=?", conn, params=(projeto_id,))
    conn.close()
    return df

def update_tarefa(tarefa_id, titulo, descricao, status, responsavel, data_vencimento):
    conn = get_connection()
    c = conn.cursor()
    c.execute('''
        UPDATE tarefas 
        SET titulo=?, descricao=?, status=?, responsavel=?, data_vencimento=?
        WHERE id=?
    ''', (titulo, descricao, status, responsavel, data_vencimento, tarefa_id))
    conn.commit()
    conn.close()

def delete_tarefa(tarefa_id):
    conn = get_connection()
    c = conn.cursor()
    c.execute('DELETE FROM tarefas WHERE id=?', (tarefa_id,))
    conn.commit()
    conn.close()

# Initialize tables
create_tables()
