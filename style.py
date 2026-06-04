import streamlit as st

def apply_custom_css():
    st.markdown("""
    <style>
    /* Estilização dos Cards de Métrica - adaptável a light/dark */
    div[data-testid="metric-container"] {
        border: 1px solid rgba(128, 128, 128, 0.2);
        padding: 20px;
        border-radius: 12px;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05), 0 2px 4px -1px rgba(0, 0, 0, 0.03);
    }
    
    /* Hover nos cards de métricas */
    div[data-testid="metric-container"]:hover {
        border-color: #4F46E5;
        transform: translateY(-2px);
        transition: all 0.3s ease;
        box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.1), 0 4px 6px -2px rgba(0, 0, 0, 0.05);
    }
    
    /* Estilização de Dataframes */
    .stDataFrame {
        border-radius: 12px;
        overflow: hidden;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05);
        border: 1px solid rgba(128, 128, 128, 0.1);
    }
    
    /* Títulos e Headers */
    h1 {
        font-weight: 800 !important;
        letter-spacing: -0.025em;
    }
    h2, h3 {
        font-weight: 700 !important;
        letter-spacing: -0.025em;
    }
    
    /* Estilização de botões principais */
    .stButton > button {
        border-radius: 8px;
        font-weight: 600;
        transition: all 0.2s ease;
        border: 1px solid rgba(128, 128, 128, 0.2);
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 6px -1px rgba(79, 70, 229, 0.2);
        border-color: #4F46E5;
        color: #4F46E5;
    }

    /* Botão Primário (Form Submit) */
    .stFormSubmitButton > button {
        background-color: #4F46E5;
        color: white;
        border: none;
    }
    .stFormSubmitButton > button:hover {
        background-color: #4338CA;
        color: white;
    }

    /* Ajuste para Expander */
    .streamlit-expanderHeader {
        font-weight: 600;
        border-radius: 8px;
        border: 1px solid rgba(128, 128, 128, 0.1);
    }
    
    /* Melhorar visual dos inputs */
    .stTextInput>div>div>input, .stTextArea>div>div>textarea, .stSelectbox>div>div>div {
        border-radius: 8px;
        border: 1px solid rgba(128, 128, 128, 0.2);
    }
    .stTextInput>div>div>input:focus, .stTextArea>div>div>textarea:focus {
        border-color: #4F46E5;
        box-shadow: 0 0 0 1px #4F46E5;
    }
    
    /* Tabs */
    .stTabs [data-baseweb="tab-list"] {
        gap: 24px;
    }
    .stTabs [data-baseweb="tab"] {
        height: 50px;
        white-space: pre-wrap;
        background-color: transparent;
        border-radius: 4px 4px 0px 0px;
        gap: 1px;
        padding-top: 10px;
        padding-bottom: 10px;
        font-weight: 600;
    }
    
    </style>
    """, unsafe_allow_html=True)
