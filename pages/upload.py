import streamlit as st
from carregar_arquivo import carregar_arquivo

# ----- Configuração da página -----------
st.set_page_config(
    page_title="Análise do seu material",
    page_icon=":robot:",
    layout="wide"
)

st.title("Análise do seu Material (Upload)")
st.divider()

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

nome_usuario = st.session_state["nome_salvo"].strip()
if nome_usuario:
    st.write(f"Olá, **{nome_usuario}**! Envie sua planilha abaixo para analisar.")
else:
    st.write("Olá! Se quiser, escreva o seu nome na barra lateral para ver a saudação personalizada.")

# ------ Upload de Arquivo -------------
upload = st.file_uploader(
    label="Anexe seu arquivo aqui:",
    type=["csv", "xlsx"]
)

if upload is not None:
    df = carregar_arquivo(upload)

    tabela = st.radio(
        label="Escolha o tipo de tabela que você deseja:",
        options=["Estática", "Dinâmica"],
        horizontal=True,
        index=0
    )

    if tabela == "Estática":
        st.table(df)
    else:
        st.data_editor(df, width="stretch")
