import streamlit as st
#Página de navegação
pg = st.navigation(
    #cada item da lista é uma página
    [
        st.Page('./pages/projeto_bk.py', title = 'Página Inicial'),
        st.Page('./pages/tabelas.py', title = 'Análise Estática'),
        st.Page('./pages/dashboard_dinamico.py', title='Dashboard Dinâmico'),
        st.Page( './pages/upload.py', title = 'Análise do seu material'),
        st.Page('./pages/baixar_arquivo.py', title='Download de Arquivo'),
        st.Page('./pages/relatorio_analise.py', title='Análise do Relatório')
    ]

)
pg.run()
