import streamlit
#A pasta .venv guarda o Python e as bibliotecas (streamlit, pandas, matplotlib, plotly) que já instalei
#O primeiro passo é importar o 'streamlit' para podermos usar essa biblioteca


import streamlit as st
import pandas as pd
import streamlit as st

# 1. Configurações da pagina e do layout da página inicial

st.set_page_config(
    page_title="Análise de Churn - Início",
    page_icon=":robot:",
    layout="wide", # o conteúdo do site ocupa todo o espaço disponível na tela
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


# 4. Adicionando um campo de entrada de texto, um de número, um de seleção, etc...para eu poder treinar ^^
#No Streamlit, qualquer elemento criado com st.sidebar.<nome_do_comando>(...)
# vai automaticamente para a coluna lateral esquerda, logo abaixo do que já foi colocado nela antes.

#campo de texto
duvida = st.sidebar.text_input(
    label = 'Deixe aqui sua dúvida ou comentário',  #Cabeçalho do widget
    placeholder = 'Digite aqui sua dúvida ou comentário', # Texto que vai aparecer dentro do widget
    help = 'Em caso de dúvida deixe um e-mail ou telefone de contato que retornaremos o mais breve possível.'
)

#Caixa de Confirmação
#O checkbox permite que o usuário desmarque a opção caso queira

Orcamento = st.sidebar.checkbox(
    label = 'Quero receber um orçamento. Autorizo entrar em contato comigo no e-mail ou celular preenchido acima.'
)

#campo de número
idade = st.sidebar.number_input(
    label = 'Digite aqui sua idade:*', #Cabeçalho do widget
    step = 1, #define de quanto em quanto será alterado o valor
    min_value = 0, #valor mínimo aceito
    max_value = 100, #valor máximo aceito
    value = 18 #número inicial que aparecerá no widget
)
#campo de seleção
estado = st.sidebar.selectbox(
    label = 'Digite aqui o estado em que você se encontra atualmente:*', #Cabeçalho do widget
    placeholder= 'Selecione ou digite o seu estado',  # Texto que vai aparecer dentro do widget
    options = sorted([
            'Acre (AC)',
            'Alagoas (AL)',
            'Amapá (AP)',
            'Amazonas (AM)',
            'Bahia (BA)',
            'Ceará (CE)',
            'Distrito Federal (DF)',
            'Espírito Santo (ES)',
            'Goiás (GO)',
            'Maranhão (MA)',
            'Mato Grosso (MT)',
            'Mato Grosso do Sul (MS)',
            'Minas Gerais (MG)',
            'Pará (PA)',
            'Paraíba (PB)',
            'Paraná (PR)',
            'Pernambuco (PE)',
            'Piauí (PI)',
            'Rio de Janeiro (RJ)',
            'Rio Grande do Norte (RN)',
            'Rio Grande do Sul (RS)',
            'Rondônia (RO)',
            'Roraima (RR)',
            'Santa Catarina (SC)',
            'São Paulo (SP)',
            'Sergipe (SE)',
            'Tocantins (TO)'
    ]),
    index = None   #indice das opções que inicializa no widget
)

#Campo de seleção única

escolaridade = st.sidebar.radio(   #uma vez que o usuário faz uma seleção não tem mais como desmarcar, uma das opções vai ficar marcada
    label = 'Grau de escolaridade:*', #Cabeçalho do widget
    options = [
        'Fundamental incompleto',
        'Fundamental completo',
        'Médio incompleto',
        'Médio completo',
        'Superior incompleto',
        'Superior completo',
        'Pós Graduação incompleta',
        'Pós graduação completa',
        'Outros (Mestrado, Doutorado, MBA, etc)'
    ],
    index = None  # indice das opções que inicializa no widget
)


#Adicionando botão enviar que quando o usuário clicar vai trazer as informações dele
#Criando o botão enviar

# Garante que temos o nome salvo na sessão numa variável limpa (sem espaços extras nas pontas)
nome_usuario = st.session_state.get("nome_salvo", "").strip()

# Cria o botão "Enviar" (fica True apenas no momento em que o usuário clica nele)
enviar = st.sidebar.button(
    label = 'Enviar'
)
# Só verifica o envio se a caixinha de orçamento/autorização estiver marcada
if Orcamento:
    # Só valida e exibe os dados quando o botão "Enviar" for clicado
    if enviar:
        # Confere se todos os campos obrigatórios têm valor preenchido
        if nome_usuario and idade and estado and escolaridade:
            #Escrever as entradas
            st.sidebar.markdown(
                f'**Nome:** {nome_usuario}\n\n'
                f'**Idade:** {idade} anos\n\n'
                f'**Estado:** {estado}\n\n'
                f'**Escolaridade:** {escolaridade}'
            )
        # Fica DENTRO do if acima para só aparecer quando tudo estiver preenchido corretamente
            st.sidebar.success('Informações salvas com sucesso!')
        else:
            st.sidebar.error('Erro: Por favor, preencha todos os campos com asterisco "*"')
# Alinhado com "if Orcamento:": executa quando a caixa de orçamento NÃO está marcada
else: st.sidebar.warning('Por favor, aceite o termo "Quero receber um orçamento."')

# Adicionando uma imagem do lado direito do site

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
caminho_logo = BASE_DIR.parent / "imagem" / "bk_logo.png"

# Cria duas colunas lado a lado: esquerda maior (2) e direita menor (1)
coluna_esquerda, coluna_direita = st.columns([2, 1])

# Tudo o que tiver 4 espaços de recuo abaixo fica DENTRO da coluna da esquerda
with coluna_esquerda:
    # 5. Criando o cabeçalho (sem "with", pois st.title é um texto simples)
    st.title("📊 Relatório de Churn e Retenção de Clientes")
    st.write(
        "Bem-vindo ao painel de análise de cancelamento (churn) da base Telco. "
        "Use a barra lateral à esquerda para navegar entre as páginas do relatório."
    )

    # 6. Criando um subtítulo
    st.header(
        "Consultoria de Análise de Dados • Diagnóstico de cancelamentos, motivos e indicadores estratégicos"
    )
    st.divider()  # Cria uma linha divisória

    # 7. Adicionando à página um cartão com os dados da empresa (também dentro da coluna_esquerda)
    with st.container(border=True):
        # Aqui tem 8 espaços de recuo porque está dentro de coluna_esquerda E dentro do container
        st.subheader("🚀 Data Insights")
        st.write(
            "Relatório preparado para apoiar decisões de retenção de clientes, "
            "identificar os principais motivos de saída e destacar oportunidades de negócio."
        )

    # Volta para 4 espaços de recuo: saiu do cartão, mas continua dentro da coluna_esquerda
    st.markdown(
        "- **Aluna:** Bruna Kansaon \n"
        "- **LinkedIn:** [Clique aqui](https://www.linkedin.com/in/bruna-kansaon-38a86549)\n"
    )

# Volta para 0 espaços: encerrou a coluna_esquerda e começou a coluna_direita
with coluna_direita:
    # 4 espaços de recuo: fica dentro da coluna_direita
    st.image(
        str(caminho_logo),
        caption="Análise de dados e retenção de clientes",
        width=350,
    )



    # RESUMO DE INDENTAÇÃO (RECUO) NO PYTHON:
    # - Indentação são os espaços no início da linha (padrão: 4 espaços ou 1 Tab).
    # - Em Python, o recuo define o que está DENTRO de um bloco (ex.: with, if, def, for).
    # - Tudo no mesmo nível de recuo pertence ao mesmo bloco.
    # - Ao sair de um bloco (ex.: sair de uma coluna ou container), volte à margem anterior.
    # - Misturar espaços e Tab no mesmo arquivo ou desalinhar linhas gera erro (IndentationError).

    # ==============================================================================
    # RESUMO DOS COMANDOS USADOS NA PÁGINA 1 (PARA QUE SERVEM E SINTAXE)
    # ==============================================================================
    #
    # [IMPORTS E CAMINHOS]
    # - import streamlit as st / import pandas as pd
    #   Para que serve: carrega bibliotecas (streamlit para a interface web e pandas para dados).
    #   Sintaxe: import streamlit as st  |  import pandas as pd
    #
    # - from pathlib import Path
    #   Para que serve: monta caminhos de pastas e arquivos de forma segura entre sistemas.
    #   Sintaxe: from pathlib import Path
    #            BASE_DIR = Path(__file__).resolve().parent
    #
    # [CONFIGURAÇÃO E MEMÓRIA DE SESSÃO]
    # - st.set_page_config(...)
    #   Para que serve: define título da aba, ícone e largura da página (chamar 1 vez no topo).
    #   Sintaxe: st.set_page_config(page_title="...", page_icon="...", layout="wide")
    #
    # - st.session_state
    #   Para que serve: guarda dados da sessão do usuário (ex.: nome_usuario) entre interações/páginas.
    #   Sintaxe: if "chave" not in st.session_state:
    #                st.session_state["chave"] = valor_inicial
    #
    # [BARRA LATERAL (st.sidebar) E CAMPOS DE ENTRADA]
    # - st.sidebar.header(...)
    #   Para que serve: cria um título de seção na barra lateral esquerda.
    #   Sintaxe: st.sidebar.header("Título da seção")
    #
    # - st.sidebar.text_input(...)
    #   Para que serve: caixa de texto na barra lateral para o usuário digitar strings.
    #   Sintaxe: st.sidebar.text_input("Rótulo", value=..., placeholder="...", help="...")
    #
    # - st.sidebar.checkbox(...)
    #   Para que serve: caixa de marcação verdadeira/falsa (True/False).
    #   Sintaxe: st.sidebar.checkbox(label="Texto da opção")
    #
    # - st.sidebar.number_input(...)
    #   Para que serve: campo numérico com passo, mínimo, máximo e valor inicial.
    #   Sintaxe: st.sidebar.number_input(label="...", step=1, min_value=0, max_value=100, value=18)
    #
    # - st.sidebar.selectbox(...)
    #   Para que serve: caixa suspensa com busca/digitação (index=None deixa vazia para mostrar placeholder).
    #   Sintaxe: st.sidebar.selectbox(label="...", options=..., index=None, placeholder="...")
    #
    # - st.sidebar.radio(...)
    #   Para que serve: seleção única entre várias opções visíveis.
    #   Sintaxe: st.sidebar.radio(label="...", options=[...], index=None)
    #
    # [LAYOUT, TEXTOS, CARTÃO E IMAGEM]
    # - st.columns(...)
    #   Para que serve: divide a área principal em colunas lado a lado conforme proporções.
    #   Sintaxe: col1, col2 = st.columns([2, 1])
    #            with col1:
    #                ...
    #
    # - st.title(...) / st.header(...) / st.subheader(...)
    #   Para que serve: exibe títulos e subtítulos em diferentes hierarquias de tamanho.
    #   Sintaxe: st.title("...")  |  st.header("...")  |  st.subheader("...")
    #
    # - st.write(...) / st.markdown(...)
    #   Para que serve: st.write() exibe textos/elementos; st.markdown() formata com Markdown (negrito, links, listas).
    #   Sintaxe: st.write("...")  |  st.markdown("- **Texto:** [Link](https://...)")
    #
    # - st.divider()
    #   Para que serve: cria uma linha horizontal separadora.
    #   Sintaxe: st.divider()
    #
    # - st.container(border=True)
    #   Para que serve: agrupa elementos dentro de uma caixa com borda.
    #   Sintaxe: with st.container(border=True):
    #                ...
    #
    # - st.image(...)
    #   Para que serve: exibe uma imagem na tela a partir de caminho de arquivo ou URL.
    #   Sintaxe: st.image(str(caminho_imagem), caption="...", width=350)
    # ==============================================================================