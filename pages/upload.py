# ==============================================================================
# 1. IMPORTAÇÃO DAS BIBLIOTECAS
# Aqui trazemos as ferramentas que o nosso código vai precisar usar.
# ==============================================================================
import streamlit as st                  # Cria o site, botões, textos e layout
import pandas as pd                     # Lê e manipula tabelas/planilhas
import matplotlib.pyplot as plt         # Cria gráficos ESTÁTICOS (imagens fixas)
import plotly.express as px             # Cria gráficos DINÂMICOS (interativos)
from carregar_arquivo import carregar_arquivo  # Importa a sua função que lê CSV/Excel


# ==============================================================================
# 2. CONFIGURAÇÃO DA PÁGINA
# Define o título da aba do navegador, o ícone e deixa a tela mais larga (wide).
# ==============================================================================
st.set_page_config(
    page_title="Análise do seu material",
    page_icon=":robot:",
    layout="wide"
)

# Escreve o título principal no topo da página e uma linha divisória logo abaixo
st.title("Análise do seu Material (Upload)")
st.divider()


# ==============================================================================
# 3. BARRA LATERAL (IDENTIFICAÇÃO PERSISTENTE)
# Guarda o nome do usuário na memória da sessão (st.session_state) para que ele
# não suma quando a pessoa troca de página no menu.
# ==============================================================================
# Se ainda não existe "nome_salvo" na memória, cria ele vazio ("")
if "nome_salvo" not in st.session_state:
    st.session_state["nome_salvo"] = ""

# Se ainda não existe "campo_nome" na memória, copia o valor de "nome_salvo"
if "campo_nome" not in st.session_state:
    st.session_state["campo_nome"] = st.session_state["nome_salvo"]

# Função que atualiza o "nome_salvo" toda vez que o usuário digita e aperta Enter
def salvar_nome():
    st.session_state["nome_salvo"] = st.session_state.get("campo_nome", "")

# Desenha a caixinha de texto na barra lateral esquerda
st.sidebar.header("Identificação")
st.sidebar.text_input(
    "Seu nome:",
    placeholder="Digite seu nome...",
    key="campo_nome",        # Liga essa caixinha à variável "campo_nome"
    on_change=salvar_nome,   # Chama a função salvar_nome quando o texto mudar
)

# Pega o nome salvo e tira espaços extras do começo/fim (.strip())
nome_usuario = st.session_state["nome_salvo"].strip()

# Se o usuário digitou um nome, mostra a saudação personalizada; senão, uma genérica
if nome_usuario:
    st.write(f"Olá, **{nome_usuario}**! Envie sua planilha abaixo para analisar.")
else:
    st.write("Olá! Se quiser, escreva o seu nome na barra lateral para ver a saudação personalizada.")


# ==============================================================================
# 4. UPLOAD DO ARQUIVO
# Cria o botão onde o usuário arrasta ou escolhe o arquivo CSV ou Excel.
# ==============================================================================
upload = st.file_uploader(
    label="Anexe seu arquivo aqui:",
    type=["csv", "xlsx"]  # Só aceita arquivos que terminam com .csv ou .xlsx
)

# Tudo abaixo só acontece SE o usuário tiver enviado algum arquivo
if upload is not None:
    # Usa a sua função personalizada para transformar o arquivo em uma tabela (df)
    df = carregar_arquivo(upload)

    if upload is not None:
    df = carregar_arquivo(upload)
    st.session_state["df_upload"] = df
    st.session_state["nome_arquivo_upload"] = upload.name

    # Mostra uma caixa verde avisando quantas linhas (len(df)) e colunas a planilha tem
    st.success(f"Arquivo carregado com sucesso! **{len(df):,} linhas** e **{len(df.columns)} colunas**.")


    # ==========================================================================
    # 5. SEÇÃO DE TABELAS (Estática paginada ou Dinâmica)
    # ==========================================================================
    st.subheader("📋 Visualização dos Dados")

    # Cria as duas bolinhas de escolha (Estática ou Dinâmica) lado a lado
    tabela = st.radio(
        label="Escolha o tipo de tabela que você deseja:",
        options=["Estática", "Dinâmica"],
        horizontal=True,
        index=0,            # 0 significa que "Estática" já começa marcada
        key="tipo_tabela"   # Nome interno único para não dar conflito com outros rádios
    )

    if tabela == "Estática":
        # Define que cada página da tabela vai mostrar no máximo 100 linhas (evita travar!)
        linhas_por_pagina = 10
        total_linhas = len(df)

        # Calcula quantas páginas existem no total (para 7.043 linhas, dá 71 páginas)
        total_paginas = (total_linhas - 1) // linhas_por_pagina + 1

        # Divide a tela em duas colunas: a da esquerda menor (1) e a da direita maior (2)
        col1, col2 = st.columns([1, 2])
        with col1:
            # Caixinha com botões - e + para o usuário escolher qual página quer ver
            pagina = st.number_input(
                f"Escolha a página (1 a {total_paginas}):",
                min_value=1,
                max_value=total_paginas,
                value=1,
                step=1
            )

        # Calcula em qual linha começar e em qual linha terminar para a página escolhida
        inicio = (pagina - 1) * linhas_por_pagina
        # min(...) garante que na última página não passe do total de linhas do arquivo
        fim = min(inicio + linhas_por_pagina, total_linhas)

        with col2:
            # Mostra um aviso azul dizendo exatamente quais linhas estão na tela
            st.info(f"Mostrando linhas **{inicio + 1}** até **{fim}** de **{total_linhas:,}** no total.")

        # df.iloc[inicio:fim] recorta só as 100 linhas daquela página e st.table desenha estático
        st.table(df.iloc[inicio:fim])

    else:
        # Se escolheu "Dinâmica", mostra a tabela editável com barra de rolagem (altura 500px)
        st.data_editor(df, width="stretch", height=500)


    # ==========================================================================
    # 6. SEÇÃO DE GRÁFICOS AUTOMÁTICOS (Estático ou Dinâmico)
    # ==========================================================================
    st.divider()
    st.subheader("📊 Gráficos da sua Planilha")

    # Botão para o usuário escolher se quer gráficos estáticos ou interativos
    tipo_grafico = st.radio(
        label="Escolha o estilo de visualização dos gráficos:",
        options=["Estático", "Dinâmico"],
        horizontal=True,
        index=1,             # 1 significa que "Dinâmico" já começa marcado
        key="tipo_grafico"
    )

    # Separa automaticamente os nomes das colunas de TEXTO (categorias)
    colunas_texto = df.select_dtypes(include=["object", "category", "bool"]).columns.tolist()
    # Separa automaticamente os nomes das colunas de NÚMEROS
    colunas_num = df.select_dtypes(include=["number"]).columns.tolist()

    # Cria duas colunas de mesmo tamanho para colocar os dois gráficos lado a lado
    col_g1, col_g2 = st.columns(2)

    # ---------------- GRÁFICO 1: BARRAS (Coluna de Texto) ----------------
    with col_g1:
        if colunas_texto:  # Só tenta desenhar se a planilha tiver pelo menos 1 coluna de texto
            # Menu suspenso para o usuário escolher qual coluna quer analisar
            col_cat = st.selectbox(
                "Escolha uma coluna de categoria (para contagem):",
                options=colunas_texto,
                key="sel_cat"
            )
            # Conta quantas vezes cada item aparece, pega os 10 maiores e transforma em tabela
            contagem = df[col_cat].value_counts().head(10).reset_index()
            # Renomeia as duas colunas dessa mini tabela para ficar bonito no gráfico
            contagem.columns = [col_cat, "Quantidade"]

            if tipo_grafico == "Dinâmico":
                # Cria gráfico de barras interativo com Plotly na cor roxa (#9B59B6)
                fig = px.bar(
                    contagem,
                    x=col_cat,
                    y="Quantidade",
                    title=f"Contagem por {col_cat} (Top 10)",
                    color_discrete_sequence=["#9B59B6"]
                )
                # Exibe o gráfico ajustado à largura da coluna
                st.plotly_chart(fig, use_container_width=True)
            else:
                # Cria gráfico de barras estático (imagem) com Matplotlib
                fig, ax = plt.subplots(figsize=(6, 4))
                ax.bar(contagem[col_cat].astype(str), contagem["Quantidade"], color="#9B59B6")
                ax.set_title(f"Contagem por {col_cat} (Top 10)")
                ax.set_ylabel("Quantidade")
                plt.xticks(rotation=30, ha="right")  # Inclina os nomes para não encavalar
                plt.tight_layout()                   # Ajusta as margens automaticamente
                st.pyplot(fig)                       # Exibe a imagem no Streamlit
        else:
            st.info("Não foram encontradas colunas de categoria (texto) nesta planilha.")

    # ---------------- GRÁFICO 2: HISTOGRAMA (Coluna Numérica) ----------------
    with col_g2:
        if colunas_num:  # Só tenta desenhar se a planilha tiver pelo menos 1 coluna numérica
            # Menu suspenso para o usuário escolher qual coluna de números quer analisar
            col_val = st.selectbox(
                "Escolha uma coluna numérica (para distribuição):",
                options=colunas_num,
                key="sel_num"
            )

            if tipo_grafico == "Dinâmico":
                # Cria histograma interativo com Plotly na cor lilás (#C39BD3)
                fig2 = px.histogram(
                    df,
                    x=col_val,
                    title=f"Distribuição de {col_val}",
                    color_discrete_sequence=["#C39BD3"]
                )
                st.plotly_chart(fig2, use_container_width=True)
            else:
                # Cria histograma estático (imagem) com Matplotlib
                fig2, ax2 = plt.subplots(figsize=(6, 4))
                # dropna() remove células vazias para não dar erro; bins=20 divide em 20 barrinhas
                ax2.hist(df[col_val].dropna(), bins=20, color="#C39BD3", edgecolor="#6C3483")
                ax2.set_title(f"Distribuição de {col_val}")
                ax2.set_xlabel(col_val)
                ax2.set_ylabel("Frequência")
                plt.tight_layout()
                st.pyplot(fig2)
        else:
            st.info("Não foram encontradas colunas numéricas nesta planilha.")
