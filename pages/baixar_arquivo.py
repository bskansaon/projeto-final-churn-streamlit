import streamlit as st
from carregar_arquivo import carregar_arquivo
from atualizar_tabela import atualizar_tabela

st.set_page_config(
    page_title="Download",
    page_icon=":robot_face:",
    layout="wide",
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

st.title("Download do arquivo")
st.divider()

upload = st.file_uploader(
    label="Anexo:",
    type=["csv", "xlsx"]
)

if upload is not None:
    df = carregar_arquivo(upload)
    indice = st.checkbox(label="O índice será incorporado ao arquivo final:")

    colunas_necessarias = {"porcentagem_comissao", "valor_venda", "valor_compra"}
    if colunas_necessarias.issubset(df.columns):
        df_atualizado = atualizar_tabela(df, indice)

        nome_arquivo = st.text_input(
            label="Nome do arquivo:",
            placeholder="Digite o nome do arquivo sem a extensão:",
            value="arquivo_atualizado"
        )

        st.download_button(
            label="Download do arquivo:",
            data=df_atualizado,
            file_name=f"{nome_arquivo}.csv",
            mime="text/csv",
            width="stretch",
        )
    else:
        st.error(
            f"O arquivo precisa ter as colunas: {', '.join(colunas_necessarias)}. "
            f"Colunas encontradas: {', '.join(df.columns)}."
        )
