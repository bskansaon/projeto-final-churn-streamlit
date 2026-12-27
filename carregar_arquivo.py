import pandas as pd

def carregar_arquivo(arquivo):
    nome = arquivo.name.lower()
    if nome.endswith(".csv"):
        return pd.read_csv(arquivo)
    if nome.endswith(".xlsx"):
        return pd.read_excel(arquivo, engine="openpyxl")
    return None
