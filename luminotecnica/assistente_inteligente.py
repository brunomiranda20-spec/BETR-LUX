from luminotecnica.interpretacao_ambiente import interpretar_ambiente
from luminotecnica.arvore_medicao import criar_arvore_medicao
from luminotecnica.configuracao_adaptativa import executar_correcao
from luminotecnica.catalogo_ambientes import AMBIENTES_NHO, REFERENCIA_NHO
from luminotecnica.diagramas_nho11 import gerar_e_abrir_diagrama


def escolher_ambiente():
    codigos = list(AMBIENTES_NHO.keys())
    print("\nIDENTIFICACAO DO AMBIENTE")

    for i, codigo in enumerate(codigos, 1):
        print(f"{i} - {AMBIENTES_NHO[codigo]['nome']}")

    while True:
        try:
            escolha = int(input("Escolha o ambiente: "))
            if 1 <= escolha <= len(codigos):
                return codigos[escolha - 1]
        except ValueError:
            pass
        print("Opcao invalida.")


def confirmar_dados(dados):
    print("\n=== CONFIGURACAO DO BETR-LUX ===")
    print("Ambiente:", AMBIENTES_NHO[dados["ambiente"]]["nome"])

    nomes = {
        "1": "Duas ou mais fileiras regulares",
        "2": "Uma luminaria central",
        "3": "Uma unica fileira de luminarias"
    }

    print("Metodo:", nomes[dados["metodo"]])

    if dados["metodo"] in ["1", "3"]:
        print("Luminarias por fileira (N):", dados["N"])

    if dados["metodo"] == "1":
        print("Quantidade de fileiras (M):", dados["M"])

    return input("\nOs dados estao corretos? (s/n): ").strip().lower() == "s"


def interpretar_com_confirmacao():
    while True:
        descricao = input(
            "\nDescreva o ambiente e a disposicao das luminarias:\n"
        )

        try:
            dados = interpretar_ambiente(descricao)
        except Exception as erro:
            print("\nGemini indisponivel:", erro)
            print("Preenchimento manual.")

            dados = {
                "ambiente": escolher_ambiente(),
                "metodo": None,
                "N": None,
                "M": None
            }

        if dados.get("ambiente") not in AMBIENTES_NHO:
            print("Ambiente nao reconhecido.")
            continue

        status = executar_correcao(dados)

        if getattr(status, "name", str(status)) != "SUCCESS":
            print("Configuracao incompleta.")
            continue

        if confirmar_dados(dados):
            return dados

        print("\nInforme novamente a descricao.")


def ler_medicoes(grupo, quantidade):
    valores = []
    print(f"\nMedicoes do grupo {grupo}:")

    for i in range(1, quantidade + 1):
        while True:
            try:
                valor = float(
                    input(f"{grupo}{i} (lux): ").replace(",", ".")
                )
                if valor >= 0:
                    valores.append(valor)
                    break
                print("O valor nao pode ser negativo.")
            except ValueError:
                print("Digite um numero valido.")

    return valores


def executar():
    print("\n======================================")
    print("                BETR-LUX")
    print("         ASSISTENTE INTELIGENTE")
    print("======================================")

    dados = interpretar_com_confirmacao()
    criterio = AMBIENTES_NHO[dados["ambiente"]]

    dados["ambiente"] = criterio["nome"]
    dados["referencia"] = criterio["iluminancia_minima"]
    dados["referencia_normativa"] = REFERENCIA_NHO
    dados["ra_minimo"] = criterio["ra_minimo"]
    dados["medicoes"] = {}

    print("\n=== REFERENCIA NORMATIVA ===")
    print("Documento:", REFERENCIA_NHO)
    print("Iluminancia de referencia:", dados["referencia"], "lux")
    print("IRC/Ra minimo:", dados["ra_minimo"])

    print("\n=== ORIENTACAO VISUAL ===")
    gerar_e_abrir_diagrama(dados["metodo"])

    input(
        "\nConsulte o diagrama aberto no navegador. "
        "Pressione ENTER para iniciar as medicoes."
    )

    print("\n=== COLETA DAS MEDICOES ===")

    if dados["metodo"] == "1":
        dados["medicoes"]["R"] = ler_medicoes("R", 8)
        dados["medicoes"]["Q"] = ler_medicoes("Q", 4)
        dados["medicoes"]["T"] = ler_medicoes("T", 4)
        dados["medicoes"]["P"] = ler_medicoes("P", 2)

    elif dados["metodo"] == "2":
        dados["medicoes"]["P"] = ler_medicoes("P", 4)

    else:
        dados["medicoes"]["Q"] = ler_medicoes("Q", 8)
        dados["medicoes"]["P"] = ler_medicoes("P", 2)

    print("\n=== EXECUCAO DA BEHAVIOR TREE ===")
    arvore = criar_arvore_medicao(dados)
    arvore.tick()

    print("\nStatus final:", arvore.root.status.name)


if __name__ == "__main__":
    executar()
