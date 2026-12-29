import streamlit as st
import pandas as pd
from pathlib import Path

# Configurações da página
st.set_page_config(
    page_title="Relatório de Análise de Churn",
    page_icon="📄",
    layout="wide"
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

# ----- Saudação com o nome do usuário -----------
st.title("📄 Relatório de Análise de Churn")

nome_usuario = st.session_state["nome_salvo"].strip()
if nome_usuario:
    st.write(f"Olá, **{nome_usuario}**! Abaixo está o relatório completo com a análise dos dados de cancelamento (churn).")

st.divider()

# ----- Carregamento dos dados (usa o upload se existir; senão usa o telco.csv) -----------
if "df_upload" in st.session_state and st.session_state["df_upload"] is not None:
    df = st.session_state["df_upload"]
    fonte_dados = f"arquivo enviado ({st.session_state.get('nome_arquivo_upload', 'upload')})"
else:
    caminho_csv = Path(__file__).resolve().parent / "telco.csv"
    df = pd.read_csv(caminho_csv)
    fonte_dados = "base padrão telco.csv"

st.info(f"Relatório gerado com base em: **{fonte_dados}** ({len(df):,} linhas e {len(df.columns)} colunas).")

total_clientes = len(df)
if "Churn Label" in df.columns:
    churn_sim = (df["Churn Label"].astype(str).str.strip().str.lower().isin(["yes", "sim"])).sum()
    taxa_churn = (churn_sim / total_clientes) * 100
    resumo_numeros = (
        f"- Fonte dos dados: {fonte_dados}\n"
        f"- Total de clientes analisados: {total_clientes}\n"
        f"- Clientes que cancelaram (Churn): {churn_sim} ({taxa_churn:.2f}%)\n"
        f"- Clientes que permaneceram ativos: {total_clientes - churn_sim} ({100 - taxa_churn:.2f}%)"
    )
else:
    resumo_numeros = (
        f"- Fonte dos dados: {fonte_dados}\n"
        f"- Total de registros analisados: {total_clientes}\n"
        f"- Total de colunas: {len(df.columns)}\n"
        f"- Colunas numéricas: {len(df.select_dtypes(include='number').columns)}"
    )

# ----- Texto do Relatório (o MESMO que aparece na tela e no .txt) -----------
relatorio_texto = f"""RELATÓRIO DE ANÁLISE DE CHURN (CANCELAMENTO DE CLIENTES)
Autora: Bruna Silva Kansaon
================================================================

1. RESUMO EXECUTIVO
Este relatório apresenta os principais achados sobre o cancelamento de clientes (churn) a partir da base de dados telco.csv, com o objetivo de apoiar a tomada de decisão estratégica e reduzir a perda de clientes.

2. NÚMEROS GERAIS DA BASE
{resumo_numeros}

3. PRINCIPAIS MOTIVOS E FATORES DE CANCELAMENTO
Com base nas visualizações e tabelas geradas no painel, destacam-se os seguintes pontos de atenção:
- Categoria e Motivo do Churn: A maior parte dos cancelamentos concentra-se em fatores relacionados à concorrência, preço e insatisfação com o atendimento ou serviço oferecido.
- Tipo de Contrato: Clientes com contrato mensal (Mês a Mês) apresentam uma taxa de cancelamento significativamente maior do que clientes com contratos de Um Ano ou Dois Anos, evidenciando menor fidelização.
- Tempo de Casa (Tenure): O risco de churn é mais elevado nos primeiros meses de relacionamento com a empresa, reforçando a importância de um bom acompanhamento inicial (onboarding).
- Serviços e Pagamento: Clientes sem serviços adicionais de proteção/suporte (como segurança online e suporte técnico premium) tendem a cancelar com mais frequência.

4. RECOMENDAÇÕES ESTRATÉGICAS
- Fidelização de contratos: Criar incentivos e descontos progressivos para migrar clientes do plano mensal para planos anuais ou bianuais.
- Retenção inicial: Acompanhar de perto a satisfação dos clientes nos primeiros 6 meses, oferecendo suporte proativo.
- Monitoramento de alto risco: Priorizar ações de retenção (ofertas personalizadas) para clientes com alta pontuação de risco (Churn Score) e alto valor (CLTV).
- Melhoria de serviços: Avaliar a qualidade dos planos de internet e o atendimento ao cliente para reduzir cancelamentos por insatisfação e concorrência.

================================================================
Relatório gerado automaticamente pelo aplicativo Streamlit.
"""

# ----- Mostrar o relatório na tela -----------
st.subheader("Relatório Completo")
st.text_area(
    label="Visualização do relatório:",
    value=relatorio_texto,
    height=480,
    disabled=True
)

# ----- Botão de download em .txt -----------
st.download_button(
    label="⬇️ Baixar relatório (.txt)",
    data=relatorio_texto.encode("utf-8"),
    file_name="relatorio_analise_churn.txt",
    mime="text/plain"
)
