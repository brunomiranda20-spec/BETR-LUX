import py_trees
from luminotecnica.avaliacao import avaliar_iluminancia


class VerificarMedicoes(py_trees.behaviour.Behaviour):
    def __init__(self, medicoes):
        super().__init__("Verificar medições")
        self.medicoes = medicoes

    def update(self):
        if not self.medicoes:
            print("Nenhuma medição disponível.")
            return py_trees.common.Status.FAILURE

        print("Medições disponíveis:", self.medicoes)
        return py_trees.common.Status.SUCCESS


class CalcularIluminancia(py_trees.behaviour.Behaviour):
    def __init__(self, medicoes, resultado):
        super().__init__("Calcular indicadores")
        self.medicoes = medicoes
        self.resultado = resultado

    def update(self):
        try:
            self.resultado.update(avaliar_iluminancia(self.medicoes))
            print("Indicadores luminotécnicos calculados.")
            return py_trees.common.Status.SUCCESS
        except (ValueError, TypeError) as erro:
            print("Erro no cálculo:", erro)
            return py_trees.common.Status.FAILURE


class ApresentarResultado(py_trees.behaviour.Behaviour):
    def __init__(self, resultado):
        super().__init__("Apresentar avaliação")
        self.resultado = resultado

    def update(self):
        print("\n--- RESULTADO LUMINOTÉCNICO ---")
        for indicador, valor in self.resultado.items():
            print(f"{indicador}: {valor:.2f}" if isinstance(valor, float)
                  else f"{indicador}: {valor}")
        return py_trees.common.Status.SUCCESS


def criar_arvore_avaliacao(medicoes):
    resultado = {}

    raiz = py_trees.composites.Sequence(
        name="Avaliação luminotécnica",
        memory=True
    )

    raiz.add_children([
        VerificarMedicoes(medicoes),
        CalcularIluminancia(medicoes, resultado),
        ApresentarResultado(resultado)
    ])

    return py_trees.trees.BehaviourTree(raiz)


if __name__ == "__main__":
    medicoes = [320, 350, 290, 400, 340]

    arvore = criar_arvore_avaliacao(medicoes)
    arvore.tick()
