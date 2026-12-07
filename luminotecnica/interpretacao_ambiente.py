import os
import json
import time

from google import genai
from luminotecnica.catalogo_ambientes import AMBIENTES_NHO


MODELO = "gemini-3.5-flash-lite"


def interpretar_ambiente(solicitacao):
    if not os.getenv("GEMINI_API_KEY"):
        raise RuntimeError("A variavel GEMINI_API_KEY nao foi encontrada.")

    cliente = genai.Client()

    opcoes = "\n".join(
        f'- "{codigo}": {dados["nome"]}'
        for codigo, dados in AMBIENTES_NHO.items()
    )

    codigos_validos = list(AMBIENTES_NHO.keys())

    instrucao = f"""
Voce e um assistente especializado em avaliacao luminotecnica.

Analise a descricao fornecida pelo tecnico e extraia somente
informacoes explicitamente identificadas.

Os ambientes cadastrados sao:

{opcoes}

Retorne exclusivamente um objeto JSON com estas propriedades:

{{
  "ambiente": "codigo do ambiente cadastrado ou outro",
  "metodo": "1, 2 ou 3, ou null",
  "N": numero inteiro ou null,
  "M": numero inteiro ou null,
  "informacoes_faltantes": []
}}

Regras:
- Utilize somente os codigos de ambiente apresentados.
- Se nao conseguir identificar o ambiente, use "outro".
- Metodo 1: duas ou mais fileiras regulares.
- Metodo 2: uma luminaria central.
- Metodo 3: uma unica fileira de luminarias.
- N representa luminarias por fileira.
- M representa quantidade de fileiras.
- Nunca invente N ou M.
- Nunca invente medicoes de iluminancia.
- Se a disposicao nao estiver clara, use null em metodo.
- Se a quantidade nao estiver informada, use null.
- Liste em informacoes_faltantes os dados que precisam
  ser confirmados pelo tecnico.
- Nao escolha um ambiente apenas pela semelhanca do nome.
- Considere a atividade descrita, e nao somente o nome do local.
"""

    for tentativa in range(3):
        try:
            resposta = cliente.models.generate_content(
                model=MODELO,
                contents=instrucao + "\n\nDescricao do tecnico:\n" + solicitacao
            )

            texto = resposta.text.strip()

            if texto.startswith("```"):
                texto = texto.split("\n", 1)[1]
                texto = texto.rsplit("```", 1)[0].strip()

            dados = json.loads(texto)

            if dados.get("ambiente") not in codigos_validos:
                raise ValueError("Ambiente retornado invalido.")

            if dados.get("metodo") not in ["1", "2", "3", None]:
                raise ValueError("Metodo retornado invalido.")

            for campo in ["N", "M"]:
                valor = dados.get(campo)
                if valor is not None and (
                    not isinstance(valor, int)
                    or isinstance(valor, bool)
                    or valor < 1
                ):
                    raise ValueError(f"Valor de {campo} invalido.")

            if not isinstance(dados.get("informacoes_faltantes"), list):
                raise ValueError("Lista de informacoes faltantes invalida.")

            return dados

        except Exception:
            if tentativa == 2:
                raise
            time.sleep(3)


if __name__ == "__main__":
    print("\n=== INTERPRETADOR BETR-LUX ===")

    solicitacao = input(
        "\nDescreva o ambiente e a disposicao das luminarias:\n"
    )

    try:
        dados = interpretar_ambiente(solicitacao)
        print("\n=== INFORMACOES INTERPRETADAS ===")
        print(json.dumps(dados, indent=4, ensure_ascii=False))

    except Exception as erro:
        print("\nNao foi possivel interpretar a solicitacao.")
        print("Detalhe:", erro)
