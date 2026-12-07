from luminotecnica.configuracao_adaptativa import executar_correcao

dados = {
    "ambiente": "sala_aula_comum",
    "metodo": "1",
    "N": None,
    "M": 3
}

print("Dados recebidos do interpretador:")
print(dados)

status = executar_correcao(dados)

print("\nDados apos a adaptacao:")
print(dados)

print("\nStatus da arvore:", status.name)
