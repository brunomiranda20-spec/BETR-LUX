import json
import time
from google import genai
from google.genai import types

MODELO = "gemini-3.5-flash-lite"


def interpretar_solicitacao(comando):
    client = genai.Client()

    prompt = f"""
    Você é um assistente especializado em luminotécnica.

    Extraia da solicitação as informações e responda
    exclusivamente em JSON válido.

    Formato:
    {{
        "ambiente": "tipo de ambiente",
        "atividade": "atividade realizada",
        "medicoes_lux": [valores numéricos encontrados]
    }}

    Regras:
    - Não invente medições.
    - Se não houver medições, retorne lista vazia.
    - Extraia somente valores de iluminância em lux.
    - Não faça cálculos nem avaliações técnicas.

    Solicitação: {comando}
    """

    ultimo_erro = None

    for tentativa in range(3):
        try:
            resposta = client.models.generate_content(
                model=MODELO,
                contents=prompt,
                config=types.GenerateContentConfig(
                    response_mime_type="application/json",
                    temperature=0
                )
            )

            dados = json.loads(resposta.text)

            if not isinstance(dados.get("medicoes_lux"), list):
                raise ValueError("Formato de medições inválido.")

            for valor in dados["medicoes_lux"]:
                if isinstance(valor, bool) or not isinstance(valor, (int, float)):
                    raise ValueError("Medição inválida.")
                if valor < 0:
                    raise ValueError("Medição negativa.")

            return dados

        except Exception as erro:
            ultimo_erro = erro
            print(f"Tentativa {tentativa + 1} não concluída.")

            if tentativa < 2:
                time.sleep(3)

    raise RuntimeError(
        f"Gemini indisponível após três tentativas: {ultimo_erro}"
    )
