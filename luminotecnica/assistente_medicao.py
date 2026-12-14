import time

from luminotecnica.arvore_medicao import criar_arvore_medicao
from luminotecnica.catalogo_ambientes import AMBIENTES_NHO, obter_ambiente


def escolher_opcao(titulo, opcoes):
    print("\n" + titulo)

    for codigo, descricao in opcoes.items():
        print(f"{codigo} - {descricao}")

    while True:
        escolha = input("Escolha uma opcao: ").strip()
        if escolha in opcoes:
            return escolha
        print("Opcao invalida. Tente novamente.")


def ler_inteiro(mensagem, minimo):
    while True:
        try:
            valor = int(input(mensagem))
            if valor >= minimo:
                return valor
            print(f"Informe um numero igual ou maior que {minimo}.")
        except ValueError:
            print("Digite um numero inteiro valido.")


def ler_medicoes(grupo, quantidade):
    print(f"\nOrigem das medicoes do grupo {grupo}:")
    print("1 - Entrada manual")
    print("2 - Sensor ROS 2")

    while True:
        origem = input("Escolha a origem: ").strip()
        if origem in ("1", "2"):
            break
        print("Opcao invalida.")

    if origem == "2":
        from luminotecnica.ros2_bridge import coletar_medicoes
        valores = coletar_medicoes(quantidade)
        print(f"Medicoes recebidas: {valores}")
        return valores

    valores = []
    print(f"\nInforme as medicoes do grupo {grupo}:")

    for i in range(1, quantidade + 1):
        while True:
            try:
                valor = float(input(f"{grupo}{i} (lux): ").replace(",", "."))
                if valor < 0:
                    print("O valor nao pode ser negativo.")
                    continue
                valores.append(valor)
                break
            except ValueError:
                print("Digite um numero valido.")

    return valores


def selecionar_ambiente_manual():
    codigos = list(AMBIENTES_NHO.keys())
    opcoes = {
        str(i + 1): AMBIENTES_NHO[codigo]["nome"]
        for i, codigo in enumerate(codigos)
    }

    escolha = escolher_opcao(
        "IDENTIFICACAO DO AMBIENTE",
        opcoes
    )

    return codigos[int(escolha) - 1]


def selecionar_metodo_manual():
    return escolher_opcao(
        "CONFIGURACAO DAS LUMINARIAS",
        {
            "1": "Duas ou mais fileiras regulares",
            "2": "Uma luminaria central",
            "3": "Uma unica fileira de luminarias"
        }
    )


def interpretar_solicitacao():
    print("\n======================================")
    print("      INTERPRETACAO COM GEMINI")
    print("======================================")

    solicitacao = input(
        "\nDescreva o ambiente e a disposicao das luminarias:\n"
    ).strip()

    if not solicitacao:
        print("Descricao vazia. Sera utilizado o preenchimento manual.")
        return None

    try:
        from luminotecnica.interpretacao_ambiente import interpretar_ambiente

        dados = interpretar_ambiente(solicitacao)

        print("\n=== SUGESTOES DO GEMINI ===")
        print("Ambiente:", AMBIENTES_NHO[dados["ambiente"]]["nome"])
        print("Metodo:", dados["metodo"])
        print("Luminarias por fileira (N):", dados["N"])
        print("Quantidade de fileiras (M):", dados["M"])

        faltantes = dados.get("informacoes_faltantes", [])
        if faltantes:
            print("Informacoes que precisam de confirmacao:")
            for item in faltantes:
                print("-", item)

        confirmar = escolher_opcao(
            "\nDeseja utilizar essas sugestoes?",
            {
                "1": "Sim, utilizar as sugestoes",
                "2": "Nao, preencher manualmente"
            }
        )

        if confirmar == "1":
            return dados

        return None

    except Exception as erro:
        print("\nNao foi possivel utilizar o Gemini.")
        print("O preenchimento manual sera disponibilizado.")
        print("Detalhe:", erro)
        return None


def executar():
    print("\n======================================")
    print("              BETR-LUX")
    print("       ASSISTENTE DE MEDICAO")
    print("======================================")

    inicio_configuracao = time.perf_counter()

    usar_llm = escolher_opcao(
        "FORMA DE IDENTIFICACAO DO AMBIENTE",
        {
            "1": "Descrever o ambiente com auxilio do Gemini",
            "2": "Preencher informacoes manualmente"
        }
    )

    interpretacao = None

    if usar_llm == "1":
        interpretacao = interpretar_solicitacao()

    if interpretacao is not None:
        codigo_ambiente = interpretacao["ambiente"]
        metodo = interpretacao.get("metodo")

        print("\nAmbiente identificado pelo Gemini.")

        if metodo not in ("1", "2", "3"):
            print("O metodo precisa ser informado manualmente.")
            metodo = selecionar_metodo_manual()

    else:
        codigo_ambiente = selecionar_ambiente_manual()
        metodo = selecionar_metodo_manual()

    ambiente_info = obter_ambiente(codigo_ambiente)
    nome_ambiente = ambiente_info["nome"]
    referencia = ambiente_info["iluminancia_minima"]

    print("\nAmbiente selecionado:", nome_ambiente)

    if referencia is not None:
        print("Referencia cadastrada:", referencia, "lux")
    else:
        print("Ambiente sem referencia cadastrada.")

    print("\nMetodo selecionado:", metodo)

    dados = {
        "ambiente": nome_ambiente,
        "referencia": referencia,
        "metodo": metodo,
        "medicoes": {}
    }

    if metodo == "1":
        print("\nMetodo selecionado: 18 pontos")

        N = interpretacao.get("N") if interpretacao else None
        M = interpretacao.get("M") if interpretacao else None

        if not isinstance(N, int) or N < 2:
            N = ler_inteiro(
                "Quantidade de luminarias por fileira (N): ", 2
            )

        if not isinstance(M, int) or M < 2:
            M = ler_inteiro(
                "Quantidade de fileiras (M): ", 2
            )

        dados["N"] = N
        dados["M"] = M

        tempo_configuracao = time.perf_counter() - inicio_configuracao
        print(f"\nTEMPO DE CONFIGURACAO: {tempo_configuracao:.2f} segundos")

        dados["medicoes"]["R"] = ler_medicoes("R", 8)
        dados["medicoes"]["Q"] = ler_medicoes("Q", 4)
        dados["medicoes"]["T"] = ler_medicoes("T", 4)
        dados["medicoes"]["P"] = ler_medicoes("P", 2)

    elif metodo == "2":
        print("\nMetodo selecionado: 4 pontos")

        tempo_configuracao = time.perf_counter() - inicio_configuracao
        print(f"\nTEMPO DE CONFIGURACAO: {tempo_configuracao:.2f} segundos")

        dados["medicoes"]["P"] = ler_medicoes("P", 4)

    else:
        print("\nMetodo selecionado: 10 pontos")

        N = interpretacao.get("N") if interpretacao else None

        if not isinstance(N, int) or N < 1:
            N = ler_inteiro(
                "Quantidade de luminarias na fileira (N): ", 1
            )

        dados["N"] = N

        tempo_configuracao = time.perf_counter() - inicio_configuracao
        print(f"\nTEMPO DE CONFIGURACAO: {tempo_configuracao:.2f} segundos")

        dados["medicoes"]["Q"] = ler_medicoes("Q", 8)
        dados["medicoes"]["P"] = ler_medicoes("P", 2)

    print("\n======================================")
    print("      EXECUTANDO ARVORE DE COMPORTAMENTO")
    print("======================================")

    arvore = criar_arvore_medicao(dados)
    arvore.tick()

    print("\nStatus final da Behavior Tree:", arvore.root.status.name)


if __name__ == "__main__":
    executar()
