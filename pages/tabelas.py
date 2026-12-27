# ------- Importando as Bibliotecas ----------
from pathlib import Path  # Ajuda a localizar o ficheiro CSV e a imagem sem depender do caminho fixo do computador
import pandas as pd  # Permite ler o CSV e calcular quantidades e agrupamentos
import streamlit as st  # Permite criar a página, a saudação, as métricas e a tabela estática
import plotly.express as px

# ----- Configuração da página -----------
st.set_page_config(
    page_title="Tabelas - Churn",
    page_icon=":robot:",
    layout="wide"
)

# ------ Caminhos e Carregamento dos Dados (FEITO ANTES das colunas!) -------------
BASE_DIR = Path(__file__).resolve().parent
caminho_grafico = BASE_DIR.parent / "imagem" / "grafico.png"

@st.cache_data
def carregar_dados():
    # Como este ficheiro fica em "pages/", o CSV costuma estar uma pasta acima ("../telco.csv")
    caminho_acima = BASE_DIR.parent / "telco.csv"
    if caminho_acima.exists():
        return pd.read_csv(caminho_acima)
    elif (BASE_DIR / "telco.csv").exists():
        return pd.read_csv(BASE_DIR / "telco.csv")
    else:
        return pd.read_csv(BASE_DIR.parent / "data" / "telco.csv")

# Carrega a tabela completa e já filtra os clientes que cancelaram
df = carregar_dados()
df_churn = df[df["Churn Label"] == "Yes"]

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

# ----- Cabeçalho da Página -----------
st.title("Tabelas Estáticas de Cancelamento (Churn)")
st.divider()

# Saudação Personalizada em cima da imagem
nome_usuario = st.session_state["nome_salvo"].strip()

if nome_usuario:
    st.write(f"Olá, **{nome_usuario}**! Bem-vindo(a) ao relatório.")
else:
    st.write(
        "Olá! Se quiser, escreva o seu nome na barra lateral para ver a saudação personalizada."
    )

# ----- Layout com 2 colunas lado a lado e borda -----------
colunas = st.columns(spec=2, border=True)

with colunas[0]:
    st.subheader("Data Analytics")
    st.write(
        "Resumo rápido da base Telco para apoiar a leitura das tabelas de cancelamento abaixo."
    )

    total_clientes = len(df)
    total_churn = len(df_churn)
    taxa_churn = (total_churn / total_clientes) * 100

    # Duas subcolunas lado a lado para os indicadores
    m1, m2 = st.columns(2)
    m1.metric("Total de Clientes", f"{total_clientes:,}".replace(",", "."))
    m2.metric("Clientes em Churn", f"{total_churn:,}".replace(",", "."))

    st.metric("Taxa Geral de Churn", f"{taxa_churn:.1f}%")

with colunas[1]:
    st.image(str(caminho_grafico), width=350)

# ----- Tabela Estática -----------
tabela_categorias = (
    df_churn["Churn Category"]
    .fillna("Não informado")
    .value_counts()
    .reset_index()
)

tabela_categorias.columns = ["Categoria de Churn", "Quantidade de Clientes"]

st.subheader("Clientes que cancelaram por categoria")
st.table(tabela_categorias)

# ----- Visualização Gráfica com Plotly (Tons de Lilás) -----------
st.divider()
st.subheader("Visualização Gráfica")

# Paleta personalizada em tons de lilás
tons_lilas = ["#6B21A8", "#9333EA", "#A855F7", "#C084FC", "#E0C3FC"]

col_g1, col_g2 = st.columns(2, border=True)

# 1. Gráfico de Rosca (Churn vs. Ativos)
with col_g1:
    tabela_status = df["Churn Label"].value_counts().reset_index()
    tabela_status.columns = ["Status", "Quantidade"]
    tabela_status["Status"] = tabela_status["Status"].replace(
        {"Yes": "Cancelou (Churn)", "No": "Ativo"}
    )

    fig_status = px.pie(
        tabela_status,
        names="Status",
        values="Quantidade",
        hole=0.45,
        title="Status Geral dos Clientes",
        color="Status",
        color_discrete_map={
            "Ativo": "#C084FC",            # Lilás suave
            "Cancelou (Churn)": "#6B21A8"  # Roxo escuro (destaque)
        },
    )
    fig_status.update_traces(textinfo="percent+label", textposition="inside")
    st.plotly_chart(fig_status, width="stretch")

# 2. Gráfico de Barras (Categorias de Churn)
with col_g2:
    fig_cat = px.bar(
        tabela_categorias,
        x="Categoria de Churn",
        y="Quantidade de Clientes",
        title="Cancelamentos por Categoria",
        text="Quantidade de Clientes",
        color="Categoria de Churn",
        color_discrete_sequence=tons_lilas,
    )
    fig_cat.update_traces(textposition="outside")
    fig_cat.update_layout(showlegend=False)
    st.plotly_chart(fig_cat, width="stretch")

# 3. Gráfico de Pizza (Cancelamentos por Tipo de Contrato)
if "Contract" in df_churn.columns:
    tabela_contrato = df_churn["Contract"].value_counts().reset_index()
    tabela_contrato.columns = ["Tipo de Contrato", "Cancelamentos"]

    fig_contrato = px.pie(
        tabela_contrato,
        names="Tipo de Contrato",
        values="Cancelamentos",
        title="Cancelamentos por Tipo de Contrato",
        color_discrete_sequence=["#7E22CE", "#A855F7", "#D8B4FE"],
    )
    fig_contrato.update_traces(textinfo="percent+value+label")
    st.plotly_chart(fig_contrato, width="stretch")
