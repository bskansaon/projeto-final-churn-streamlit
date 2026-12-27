from pathlib import Path
import pandas as pd
import plotly.express as px
import streamlit as st

# ----- Configuração da página -----------
st.set_page_config(
    page_title="Dashboard Dinâmico - Churn",
    page_icon="💜",
    layout="wide"
)

# ------ Caminhos e Carregamento dos Dados -------------
BASE_DIR = Path(__file__).resolve().parent

@st.cache_data
def carregar_dados():
    caminho_acima = BASE_DIR.parent / "telco.csv"
    if caminho_acima.exists():
        return pd.read_csv(caminho_acima)
    elif (BASE_DIR / "telco.csv").exists():
        return pd.read_csv(BASE_DIR / "telco.csv")
    else:
        return pd.read_csv(BASE_DIR.parent / "data" / "telco.csv")

df = carregar_dados()

# ----- Barra Lateral (Identificação + Filtros Dinâmicos) -----------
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

st.sidebar.divider()
st.sidebar.header("Filtros Dinâmicos")

# Prepara a coluna de Categoria sem valores vazios
df["Churn Category"] = df["Churn Category"].fillna("Não informado")

# Filtro de Categoria de Churn
categorias_disponiveis = sorted(df["Churn Category"].unique())
categorias_selecionadas = st.sidebar.multiselect(
    "Categoria de Churn:",
    options=categorias_disponiveis,
    default=categorias_disponiveis,
)

# Filtro de Tipo de Contrato (se a coluna existir no CSV)
if "Contract" in df.columns:
    contratos_disponiveis = sorted(df["Contract"].dropna().unique())
    contratos_selecionados = st.sidebar.multiselect(
        "Tipo de Contrato:",
        options=contratos_disponiveis,
        default=contratos_disponiveis,
    )
    df_filtrado = df[
        (df["Churn Category"].isin(categorias_selecionadas)) &
        (df["Contract"].isin(contratos_selecionados))
    ]
else:
    df_filtrado = df[df["Churn Category"].isin(categorias_selecionadas)]

df_churn_filtrado = df_filtrado[df_filtrado["Churn Label"] == "Yes"]

# ----- Cabeçalho -----------
st.title("Dashboard Dinâmico de Cancelamento (Churn)")
nome_usuario = st.session_state["nome_salvo"].strip()
if nome_usuario:
    st.write(f"Olá, **{nome_usuario}**! Use os filtros na barra lateral para ver os gráficos se atualizarem.")
else:
    st.write("Use os filtros na barra lateral para interagir com os dados e ver os gráficos se atualizarem.")

st.divider()

# Aviso caso o usuário desmarque todos os filtros
if df_filtrado.empty:
    st.warning("Nenhum dado encontrado para os filtros selecionados. Selecione ao menos uma opção na barra lateral.")
    st.stop()

# ----- Indicadores (KPIs) Dinâmicos -----------
total_clientes = len(df_filtrado)
total_churn = len(df_churn_filtrado)
taxa_churn = (total_churn / total_clientes) * 100 if total_clientes > 0 else 0

k1, k2, k3 = st.columns(3, border=True)
k1.metric("Clientes Filtrados", f"{total_clientes:,}".replace(",", "."))
k2.metric("Cancelamentos (Churn)", f"{total_churn:,}".replace(",", "."))
k3.metric("Taxa de Churn", f"{taxa_churn:.1f}%")

# ----- Gráficos Dinâmicos em Tons de Lilás -----------
tons_lilas = ["#6B21A8", "#9333EA", "#A855F7", "#C084FC", "#E0C3FC"]

col_g1, col_g2 = st.columns(2, border=True)

with col_g1:
    tabela_status = df_filtrado["Churn Label"].value_counts().reset_index()
    tabela_status.columns = ["Status", "Quantidade"]
    tabela_status["Status"] = tabela_status["Status"].replace(
        {"Yes": "Cancelou (Churn)", "No": "Ativo"}
    )

    fig_status = px.pie(
        tabela_status,
        names="Status",
        values="Quantidade",
        hole=0.45,
        title="Status dos Clientes (Dinâmico)",
        color="Status",
        color_discrete_map={
            "Ativo": "#C084FC",
            "Cancelou (Churn)": "#6B21A8",
        },
    )
    fig_status.update_traces(textinfo="percent+label", textposition="inside")
    st.plotly_chart(fig_status, width="stretch")

with col_g2:
    tabela_cat = (
        df_churn_filtrado["Churn Category"]
        .value_counts()
        .reset_index()
    )
    tabela_cat.columns = ["Categoria", "Quantidade"]

    fig_cat = px.bar(
        tabela_cat,
        x="Categoria",
        y="Quantidade",
        title="Cancelamentos por Categoria",
        text="Quantidade",
        color="Categoria",
        color_discrete_sequence=tons_lilas,
    )
    fig_cat.update_traces(textposition="outside")
    fig_cat.update_layout(showlegend=False)
    st.plotly_chart(fig_cat, width="stretch")

# Gráfico extra por Tipo de Contrato
if "Contract" in df_churn_filtrado.columns and not df_churn_filtrado.empty:
    tabela_contrato = df_churn_filtrado["Contract"].value_counts().reset_index()
    tabela_contrato.columns = ["Tipo de Contrato", "Cancelamentos"]

    fig_contrato = px.bar(
        tabela_contrato,
        x="Tipo de Contrato",
        y="Cancelamentos",
        title="Cancelamentos por Tipo de Contrato",
        text="Cancelamentos",
        color="Tipo de Contrato",
        color_discrete_sequence=["#7E22CE", "#A855F7", "#D8B4FE"],
    )
    fig_contrato.update_traces(textposition="outside")
    fig_contrato.update_layout(showlegend=False)
    st.plotly_chart(fig_contrato, width="stretch")

# ----- Tabela Dinâmica no Final -----------
with st.expander("Ver dados filtrados na tabela"):
    st.dataframe(df_filtrado, width="stretch")
