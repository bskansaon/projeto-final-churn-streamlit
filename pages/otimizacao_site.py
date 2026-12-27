# Importar bibliotecas
import time
import numpy as np
import pandas as pd
import streamlit as st

# Configurações da página
st.set_page_config(
    page_title='Aula 02 - Otimização',
    page_icon=':robot:',
    layout='wide'
)

# ----- Barra Lateral (Identificação Persistente) -----------
if "nome_salvo" not in st.session_state:
    st.session_state["nome_salvo"] = ""
if "campo_nome" not in st.session_state:
    st.session_state["campo_nome"] = st.session_state["nome_salvo"]

def salvar_nome():
    st.session_state["nome_salvo"] = st.session_state.get("campo_nome", "")

st.sidebar.header("Identificação")
st.sidebar.text_input(
    "Seu nome:",
    placeholder="Digite seu nome...",
    key="campo_nome",
    on_change=salvar_nome,
)

# ----- Função com Cache (definida ANTES de ser chamada!) -----------
@st.cache_data
def carregar_dados(linhas):
    # Simular latência de processamento do site
    time.sleep(3)
    dados = pd.DataFrame(
        np.random.randn(linhas, 4),
        columns=[f'col_{c}' for c in range(1, 5)]
    )

    # Simular transformação de dados
    dados = dados.apply(lambda x: x * 100)
    return dados

# ----- Conteúdo da Página -----------
st.title('Otimização')

nome_usuario = st.session_state["nome_salvo"].strip()
if nome_usuario:
    st.write(f"Olá, **{nome_usuario}**! Teste o cache selecionando a mesma quantidade de linhas duas vezes.")

# Slider para selecionar a quantidade de linhas
linhas = st.slider(
    label='Quantidade de linhas para processar:',
    min_value=5_000,
    max_value=100_000,
    step=5_000,
    value=50_000
)

t_i = time.time()
df = carregar_dados(linhas)
t_f = time.time()

# Mostrar o resultado
st.success(f"Operação concluída em {t_f - t_i:.2f} segundos")
st.dataframe(df, width="stretch")
