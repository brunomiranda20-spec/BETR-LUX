import py_trees


class CompletarConfiguracao(py_trees.behaviour.Behaviour):
    def __init__(self, dados):
        super().__init__("Completar configuracao do ambiente")
        self.dados = dados

    def ler_inteiro(self, mensagem, minimo):
        while True:
            try:
                valor = int(input(mensagem))
                if valor >= minimo:
                    return valor
                print(f"Informe um valor maior ou igual a {minimo}.")
            except ValueError:
                print("Digite um numero inteiro valido.")

    def update(self):
        print("\n=== VERIFICACAO ADAPTATIVA ===")

        metodo = self.dados.get("metodo")

        if metodo not in ["1", "2", "3"]:
            print("A disposicao das luminarias nao foi identificada.")
            print("1 - Duas ou mais fileiras regulares")
            print("2 - Uma luminaria central")
            print("3 - Uma unica fileira")

            while True:
                metodo = input("Escolha o metodo: ").strip()
                if metodo in ["1", "2", "3"]:
                    self.dados["metodo"] = metodo
                    break
                print("Opcao invalida.")

        if metodo in ["1", "3"]:
            minimo = 2 if metodo == "1" else 1
            N = self.dados.get("N")

            if not isinstance(N, int) or isinstance(N, bool) or N < minimo:
                print("Quantidade de luminarias por fileira ausente ou invalida.")
                self.dados["N"] = self.ler_inteiro(
                    "Informe a quantidade de luminarias por fileira (N): ",
                    minimo
                )

        if metodo == "1":
            M = self.dados.get("M")

            if not isinstance(M, int) or isinstance(M, bool) or M < 2:
                print("Quantidade de fileiras ausente ou invalida.")
                self.dados["M"] = self.ler_inteiro(
                    "Informe a quantidade de fileiras (M): ", 2
                )

        print("\nConfiguracao validada.")
        return py_trees.common.Status.SUCCESS


def executar_correcao(dados):
    raiz = py_trees.composites.Sequence(
        name="Correcao adaptativa",
        memory=True
    )

    raiz.add_child(CompletarConfiguracao(dados))

    arvore = py_trees.trees.BehaviourTree(raiz)
    arvore.tick()

    return arvore.root.status
