import time
import numpy as np
import pandas as pd
import streamlit as st

def carregar_dados(linhas):
#simular latencia de processamento do site
    time.sleep(3)
    dados = pd.DataFrame(
    np.random.randn(linhas, 4),
    columns = [f'col_{c}' for c in range (1,5)]
    )

#Simular transformação de dados
    dados = dados.apply(lambda x: x * 100)
    return dados