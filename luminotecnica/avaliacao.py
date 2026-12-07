import numpy as np


def avaliar_iluminancia(medicoes):
    """
    Avalia um conjunto de medições de iluminância em lux.
    """

    valores = np.array(medicoes, dtype=float)

    if valores.size == 0:
        raise ValueError("Informe pelo menos uma medição.")

    if not np.all(np.isfinite(valores)) or np.any(valores < 0):
        raise ValueError("As medições devem ser números válidos e não negativos.")

    media = float(np.mean(valores))
    minima = float(np.min(valores))
    maxima = float(np.max(valores))

    uniformidade = minima / media if media > 0 else 0.0

    return {
        "quantidade_medicoes": int(valores.size),
        "iluminancia_media": media,
        "iluminancia_minima": minima,
        "iluminancia_maxima": maxima,
        "uniformidade": uniformidade
    }
