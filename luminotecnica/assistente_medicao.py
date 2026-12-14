from luminotecnica.arvore_medicao import criar_arvore_medicao


def escolher_opcao(titulo, opcoes):
    print("\n" + titulo)

    for codigo, descricao in opcoes.items():
        print(f"{codigo} - {descricao}")

    while True:
        escolha = input("Escolha uma opcao: ").strip()
        if escolha in opcoes:
            return escolha
        print("Opcao invalida. Tente novamente.")


def ler_medicoes(grupo, quantidade):
    print(f"\nOrigem das medicoes do grupo {grupo}:")
    print("1 - Entrada manual")
    print("2 - Sensor ROS 2")
    origem = input("Escolha a origem: ").strip()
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

def ler_inteiro(mensagem, minimo):
    while True:
        try:
            valor = int(input(mensagem))
            if valor >= minimo:
                return valor
            print(f"Informe um numero igual ou maior que {minimo}.")
        except ValueError:
            print("Digite um numero inteiro valido.")


def executar():
    print("\n======================================")
    print("              BETR-LUX")
    print("       ASSISTENTE DE MEDICAO")
    print("======================================")

    ambiente = escolher_opcao(
        "1. IDENTIFICACAO DO AMBIENTE",
        {
            "1": "Sala de aula comum",
            "2": "Area de leitura em biblioteca",
            "3": "Outro ambiente"
        }
    )

    referencias = {
        "1": ("Sala de aula comum", 300),
        "2": ("Area de leitura em biblioteca", 500),
        "3": ("Outro ambiente", None)
    }

    nome_ambiente, referencia = referencias[ambiente]

    print("\nAmbiente selecionado:", nome_ambiente)

    if referencia is not None:
        print("Referencia cadastrada:", referencia, "lux")
    else:
        print("Ambiente sem referencia cadastrada.")

    metodo = escolher_opcao(
        "\n2. CONFIGURACAO DAS LUMINARIAS",
        {
            "1": "Duas ou mais fileiras regulares",
            "2": "Uma luminaria central",
            "3": "Uma unica fileira de luminarias"
        }
    )

    dados = {
        "ambiente": nome_ambiente,
        "referencia": referencia,
        "metodo": metodo,
        "medicoes": {}
    }

    if metodo == "1":
        print("\nMetodo selecionado: 18 pontos")

        dados["N"] = ler_inteiro(
            "Quantidade de luminarias por fileira (N): ", 2
        )
        dados["M"] = ler_inteiro(
            "Quantidade de fileiras (M): ", 2
        )

        dados["medicoes"]["R"] = ler_medicoes("R", 8)
        dados["medicoes"]["Q"] = ler_medicoes("Q", 4)
        dados["medicoes"]["T"] = ler_medicoes("T", 4)
        dados["medicoes"]["P"] = ler_medicoes("P", 2)

    elif metodo == "2":
        print("\nMetodo selecionado: 4 pontos")
        dados["medicoes"]["P"] = ler_medicoes("P", 4)

    else:
        print("\nMetodo selecionado: 10 pontos")

        dados["N"] = ler_inteiro(
            "Quantidade de luminarias na fileira (N): ", 1
        )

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
