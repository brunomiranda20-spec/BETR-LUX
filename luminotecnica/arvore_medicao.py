import py_trees

from luminotecnica.metodologia_nho11 import (
    calcular_multifileiras,
    calcular_luminaria_central,
    calcular_fileira_unica
)


class VerificarDados(py_trees.behaviour.Behaviour):
    def __init__(self, dados):
        super().__init__("Verificar dados")
        self.dados = dados

    def update(self):
        if not self.dados.get("medicoes"):
            print("Dados de medição ausentes.")
            return py_trees.common.Status.FAILURE
        return py_trees.common.Status.SUCCESS


class CalcularResultado(py_trees.behaviour.Behaviour):
    def __init__(self, dados):
        super().__init__("Calcular iluminância")
        self.dados = dados

    def update(self):
        try:
            d = self.dados["medicoes"]
            metodo = self.dados["metodo"]

            if metodo == "1":
                resultado = calcular_multifileiras(
                    d["R"], d["Q"], d["T"], d["P"],
                    self.dados["N"], self.dados["M"]
                )
            elif metodo == "2":
                resultado = calcular_luminaria_central(d["P"])
            else:
                resultado = calcular_fileira_unica(
                    d["Q"], d["P"], self.dados["N"]
                )

            self.dados["resultado"] = resultado
            return py_trees.common.Status.SUCCESS

        except (ValueError, KeyError, TypeError) as erro:
            print("Falha no cálculo:", erro)
            return py_trees.common.Status.FAILURE


class AvaliarReferencia(py_trees.behaviour.Behaviour):
    def __init__(self, dados):
        super().__init__("Avaliar referência")
        self.dados = dados

    def update(self):
        referencia = self.dados.get("referencia")
        media = self.dados["resultado"]["iluminancia_media"]

        if referencia is None:
            self.dados["comparacao"] = "Sem referência cadastrada"
        elif media >= referencia:
            self.dados["comparacao"] = "Atinge a referência cadastrada"
        else:
            self.dados["comparacao"] = "Abaixo da referência cadastrada"

        return py_trees.common.Status.SUCCESS


class ApresentarRelatorio(py_trees.behaviour.Behaviour):
    def __init__(self, dados):
        super().__init__("Relatório BETR-LUX")
        self.dados = dados

    def update(self):
        d = self.dados
        r = d["resultado"]
        media = r["iluminancia_media"]
        referencia = d.get("referencia")

        print("\n" + "=" * 48)
        print("              RELATÓRIO BETR-LUX")
        print("=" * 48)
        print("Ambiente:", d["ambiente"])
        print("Referência metodológica:", d.get("referencia_normativa", "NHO 11"))
        print("Método:", r["metodo"])
        print("Pontos considerados:", r["quantidade_pontos"])

        print("\nRESULTADO")
        print(f"Iluminância média: {media:.2f} lux")

        if referencia is not None:
            diferenca = media - referencia
            print(f"Referência de iluminância: {referencia} lux")
            print(f"Diferença: {diferenca:+.2f} lux")
            print("Comparação:", d["comparacao"])

        print("\nMÉDIAS DOS GRUPOS")
        for grupo, valor in r["medias_grupos"].items():
            print(f"Grupo {grupo}: {valor:.2f} lux")

        print("\nOBSERVAÇÕES")
        print("Índice de reprodução de cor (Ra):")
        print("Referência cadastrada:", d.get("ra_minimo", "Não informada"))
        print("Ra não foi medido nesta avaliação.")

        print("\nLimitação: resultado indicativo, baseado nos dados")
        print("informados. Não representa certificação de conformidade.")
        print("=" * 48)

        return py_trees.common.Status.SUCCESS



class ExibirMapa(py_trees.behaviour.Behaviour):
    def __init__(self, dados):
        super().__init__("Mapa de iluminancia")
        self.dados = dados

    def update(self):
        if self.dados["metodo"] != "1":
            print("\nMapa 2D disponivel para o metodo de 18 pontos.")
            return py_trees.common.Status.SUCCESS

        try:
            from luminotecnica.mapa_iluminancia import gerar_mapa_iluminancia

            d = self.dados["medicoes"]
            valores = d["R"] + d["Q"] + d["T"] + d["P"]

            gerar_mapa_iluminancia(valores)

            return py_trees.common.Status.SUCCESS

        except Exception as erro:
            print("Nao foi possivel gerar o mapa:", erro)
            return py_trees.common.Status.FAILURE

def criar_arvore_medicao(dados):
    raiz = py_trees.composites.Sequence(
        name="Fluxo principal BETR-LUX",
        memory=True
    )

    raiz.add_children([
        VerificarDados(dados),
        CalcularResultado(dados),
        AvaliarReferencia(dados),
        ApresentarRelatorio(dados),
        ExibirMapa(dados)
    ])

    return py_trees.trees.BehaviourTree(raiz)

