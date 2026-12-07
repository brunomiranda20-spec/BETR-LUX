import numpy as np


def validar_medicoes(medicoes, quantidade, grupo):
    valores = np.asarray(medicoes, dtype=float)

    if valores.size != quantidade:
        raise ValueError(
            f"O grupo {grupo} deve conter exatamente {quantidade} medicoes."
        )

    if not np.all(np.isfinite(valores)) or np.any(valores < 0):
        raise ValueError(
            f"O grupo {grupo} possui valores invalidos."
        )

    return float(np.mean(valores))


def calcular_multifileiras(R, Q, T, P, N, M):
    """
    NHO 11 - Anexo 1, item 1.
    Duas ou mais fileiras regulares de luminarias.
    R: 8 pontos; Q: 4 pontos; T: 4 pontos; P: 2 pontos.
    N: luminarias por fileira.
    M: quantidade de fileiras.
    """
    if not isinstance(N, int) or not isinstance(M, int) or N < 2 or M < 2:
        raise ValueError("N e M devem ser inteiros maiores ou iguais a 2.")

    media_R = validar_medicoes(R, 8, "R")
    media_Q = validar_medicoes(Q, 4, "Q")
    media_T = validar_medicoes(T, 4, "T")
    media_P = validar_medicoes(P, 2, "P")

    iluminancia_media = (
        media_R * (N - 1) * (M - 1)
        + media_Q * (N - 1)
        + media_T * (M - 1)
        + media_P
    ) / (N * M)

    return {
        "metodo": "Duas ou mais fileiras regulares",
        "quantidade_pontos": 18,
        "iluminancia_media": iluminancia_media,
        "medias_grupos": {
            "R": media_R,
            "Q": media_Q,
            "T": media_T,
            "P": media_P
        },
        "N": N,
        "M": M
    }


def calcular_luminaria_central(P):
    """
    NHO 11 - Anexo 1, item 2.
    Uma luminaria central, com quatro pontos.
    """
    media_P = validar_medicoes(P, 4, "P")

    return {
        "metodo": "Luminaria central",
        "quantidade_pontos": 4,
        "iluminancia_media": media_P,
        "medias_grupos": {"P": media_P}
    }


def calcular_fileira_unica(Q, P, N):
    """
    NHO 11 - Anexo 1, item 3.
    Uma unica fileira de luminarias.
    Q: 8 pontos; P: 2 pontos.
    N: quantidade de luminarias na fileira.
    """
    if not isinstance(N, int) or N < 1:
        raise ValueError("N deve ser um inteiro maior ou igual a 1.")

    media_Q = validar_medicoes(Q, 8, "Q")
    media_P = validar_medicoes(P, 2, "P")

    iluminancia_media = (
        media_Q * (N - 1) + media_P
    ) / N

    return {
        "metodo": "Uma unica fileira de luminarias",
        "quantidade_pontos": 10,
        "iluminancia_media": iluminancia_media,
        "medias_grupos": {
            "Q": media_Q,
            "P": media_P
        },
        "N": N
    }
