import py_trees

from luminotecnica.comportamentos import (
    VerificarMedicoes,
    CalcularIluminancia
)
from luminotecnica.criterios_normativos import avaliar_criterios


class AvaliarParametros(py_trees.behaviour.Behaviour):
    def __init__(self, resultado, atividade, avaliacao):
        super().__init__("Avaliar parametros luminotecnicos")
        self.resultado = resultado
        self.atividade = atividade
        self.avaliacao = avaliacao

    def update(self):
        try:
            self.avaliacao.update(
                avaliar_criterios(self.resultado, self.atividade)
            )
            print("Parametros de referencia avaliados.")
            return py_trees.common.Status.SUCCESS
        except (ValueError, KeyError) as erro:
            print("Erro na avaliacao:", erro)
            return py_trees.common.Status.FAILURE


class ApresentarResultado(py_trees.behaviour.Behaviour):
    def __init__(self, resultado, avaliacao):
        super().__init__("Apresentar resultado final")
        self.resultado = resultado
        self.avaliacao = avaliacao

    def update(self):
        print("\n--- RELATORIO BETR-LUX ---")
        print(f"Iluminancia media: {self.resultado['iluminancia_media']:.2f} lux")
        print(f"Iluminancia minima: {self.resultado['iluminancia_minima']:.2f} lux")
        print(f"Uniformidade: {self.resultado['uniformidade']:.2f}")

        print("\n--- AVALIACAO DOS PARAMETROS ---")
        print("Ambiente:", self.avaliacao["ambiente"])
        print("Referencia:", self.avaliacao["referencia"])

        for nome, chave in [
            ("Iluminancia", "iluminancia_atendida"),
            ("Uniformidade", "uniformidade_atendida")
        ]:
            situacao = "ATENDE" if self.avaliacao[chave] else "NAO ATENDE"
            print(f"{nome}: {situacao}")

        print("\nResultado:", self.avaliacao["resultado_indicativo"])
        print("Nao avaliados:", ", ".join(
            self.avaliacao["criterios_nao_avaliados"]
        ))
        print("\nAvaliacao indicativa, nao uma certificacao normativa.")

        return py_trees.common.Status.SUCCESS


def criar_arvore_betr_lux(medicoes, atividade="sala_aula_comum"):
    resultado = {}
    avaliacao = {}

    raiz = py_trees.composites.Sequence(
        name="Fluxo BETR-LUX",
        memory=True
    )

    raiz.add_children([
        VerificarMedicoes(medicoes),
        CalcularIluminancia(medicoes, resultado),
        AvaliarParametros(resultado, atividade, avaliacao),
        ApresentarResultado(resultado, avaliacao)
    ])

    return py_trees.trees.BehaviourTree(raiz)


if __name__ == "__main__":
    medicoes = [330, 340, 350, 335, 345]

    arvore = criar_arvore_betr_lux(medicoes)
    arvore.tick()

    print("\nStatus da arvore:", arvore.root.status.name)
