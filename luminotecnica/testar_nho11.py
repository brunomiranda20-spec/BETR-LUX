from luminotecnica.metodologia_nho11 import (
    calcular_multifileiras,
    calcular_luminaria_central,
    calcular_fileira_unica
)

print("\n=== TESTE 1: DUAS OU MAIS FILEIRAS REGULARES ===")

resultado = calcular_multifileiras(
    R=[400, 420, 410, 430, 440, 460, 450, 470],
    Q=[300, 320, 310, 330],
    T=[250, 270, 260, 280],
    P=[200, 220],
    N=3,
    M=2
)

print("Pontos:", resultado["quantidade_pontos"])
print("Iluminancia media:", round(resultado["iluminancia_media"], 2), "lux")


print("\n=== TESTE 2: LUMINARIA CENTRAL ===")

resultado = calcular_luminaria_central(
    P=[300, 320, 310, 330]
)

print("Pontos:", resultado["quantidade_pontos"])
print("Iluminancia media:", round(resultado["iluminancia_media"], 2), "lux")


print("\n=== TESTE 3: FILEIRA UNICA ===")

resultado = calcular_fileira_unica(
    Q=[300, 310, 320, 330, 340, 350, 360, 370],
    P=[250, 270],
    N=4
)

print("Pontos:", resultado["quantidade_pontos"])
print("Iluminancia media:", round(resultado["iluminancia_media"], 2), "lux")

print("\n=== TESTES CONCLUIDOS ===")
