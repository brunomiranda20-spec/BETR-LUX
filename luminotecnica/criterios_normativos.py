REFERENCIA_NORMATIVA = "ABNT NBR ISO/CIE 8995-1:2013"

CRITERIOS = {
    "sala_aula_comum": {
        "ambiente": "Sala de aula comum",
        "iluminancia_mantida": 300,
        "uniformidade_minima": 0.70,
        "ugr_limite": 19,
        "ra_minimo": 80
    },

    "area_leitura_biblioteca": {
        "ambiente": "Área de leitura em biblioteca",
        "iluminancia_mantida": 500,
        "uniformidade_minima": 0.70,
        "ugr_limite": 19,
        "ra_minimo": 80
    }
}


def avaliar_criterios(resultado, atividade):
    if atividade not in CRITERIOS:
        raise ValueError("Atividade sem critérios cadastrados.")

    criterio = CRITERIOS[atividade]

    iluminancia = resultado["iluminancia_media"]
    uniformidade = resultado["uniformidade"]

    iluminancia_ok = iluminancia >= criterio["iluminancia_mantida"]
    uniformidade_ok = uniformidade >= criterio["uniformidade_minima"]

    return {
        "referencia": REFERENCIA_NORMATIVA,
        "ambiente": criterio["ambiente"],
        "iluminancia_media": iluminancia,
        "iluminancia_referencia": criterio["iluminancia_mantida"],
        "iluminancia_atendida": iluminancia_ok,
        "uniformidade": uniformidade,
        "uniformidade_referencia": criterio["uniformidade_minima"],
        "uniformidade_atendida": uniformidade_ok,
        "resultado_indicativo": (
            "ATENDE AOS PARAMETROS AVALIADOS"
            if iluminancia_ok and uniformidade_ok
            else "NAO ATENDE AOS PARAMETROS AVALIADOS"
        ),
        "criterios_nao_avaliados": [
            "UGR - ofuscamento",
            "Ra - reproducao de cor"
        ]
    }
