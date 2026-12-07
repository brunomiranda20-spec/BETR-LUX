REFERENCIA_NHO = "Fundacentro - NHO 11 (2018)"

AMBIENTES_NHO = {
    "sala_aula_comum": {
        "nome": "Sala de aula",
        "iluminancia_minima": 300,
        "ra_minimo": 80,
        "observacao": "Sala de aulas"
    },
    "sala_aula_noturna": {
        "nome": "Sala de aulas noturnas e educação de adultos",
        "iluminancia_minima": 500,
        "ra_minimo": 80,
        "observacao": ""
    },
    "area_leitura_biblioteca": {
        "nome": "Sala de leitura",
        "iluminancia_minima": 500,
        "ra_minimo": 80,
        "observacao": "Recomenda-se iluminação controlável"
    },
    "laboratorio_aplicacao": {
        "nome": "Sala de aplicação e laboratórios",
        "iluminancia_minima": 500,
        "ra_minimo": 80,
        "observacao": ""
    },
    "laboratorio_informatica": {
        "nome": "Sala de ensino de computador",
        "iluminancia_minima": 500,
        "ra_minimo": 80,
        "observacao": "Atenção a reflexos e ofuscamento em monitores"
    },
    "laboratorio_linguistico": {
        "nome": "Laboratório linguístico",
        "iluminancia_minima": 300,
        "ra_minimo": 80,
        "observacao": ""
    },
    "oficina_ensino": {
        "nome": "Oficina de ensino",
        "iluminancia_minima": 500,
        "ra_minimo": 80,
        "observacao": ""
    },
    "sala_professores": {
        "nome": "Sala dos professores",
        "iluminancia_minima": 300,
        "ra_minimo": 80,
        "observacao": ""
    },
    "corredor_circulacao": {
        "nome": "Área de circulação e corredor",
        "iluminancia_minima": 100,
        "ra_minimo": 40,
        "observacao": "Iluminância de referência no plano usual de medição"
    },
    "saguao_entrada": {
        "nome": "Saguão de entrada",
        "iluminancia_minima": 100,
        "ra_minimo": 60,
        "observacao": ""
    },
    "escada": {
        "nome": "Escada e escada rolante",
        "iluminancia_minima": 150,
        "ra_minimo": 40,
        "observacao": ""
    },
    "outro": {
        "nome": "Outro ambiente",
        "iluminancia_minima": None,
        "ra_minimo": None,
        "observacao": "Requer associação técnica a uma atividade da norma"
    }
}


def obter_ambiente(codigo):
    if codigo not in AMBIENTES_NHO:
        raise ValueError("Ambiente não cadastrado.")
    return AMBIENTES_NHO[codigo]
