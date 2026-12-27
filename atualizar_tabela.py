
def atualizar_tabela(df, indice):

    #Adicionar colunas à tabela

    df["porcentagem_comissao"] = round(df["porcentagem_comissao"].str.replace("%", "").astype(float)/100,3)
    df["pagar_comissao"] = round(df["valor_venda"] * df["porcentagem_comissao"],2)
    df["lucro"] = round(df["valor_venda"] - df["valor_compra"] - df["pagar_comissao"],2)
    df["porcentagem_comissao"] = round(df["porcentagem_comissao"] * 100, 2).astype(str) + "%"
    return df.to_csv(index=indice).encode('utf-8')