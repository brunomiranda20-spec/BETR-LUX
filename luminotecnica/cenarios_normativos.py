from luminotecnica.avaliacao import avaliar_iluminancia
from luminotecnica.criterios_normativos import avaliar_criterios

cenarios = {
    "A - Iluminacao uniforme": [330, 340, 350, 335, 345],
    "B - Baixa iluminancia": [80, 90, 75, 85, 95],
    "C - Iluminacao heterogenea": [100, 180, 300, 450, 600]
}

atividade = "sala_aula_comum"

for nome, medicoes in cenarios.items():
    resultado = avaliar_iluminancia(medicoes)
    avaliacao = avaliar_criterios(resultado, atividade)

    print("\n" + "=" * 55)
    print(nome)
    print("=" * 55)

    print(f"Iluminancia media: {resultado['iluminancia_media']:.2f} lux")
    print(f"Iluminancia minima: {resultado['iluminancia_minima']:.2f} lux")
    print(f"Iluminancia maxima: {resultado['iluminancia_maxima']:.2f} lux")
    print(f"Uniformidade: {resultado['uniformidade']:.2f}")

    print("\nComparacao com os parametros:")
    print(
        "Iluminancia: "
        + ("ATENDE" if avaliacao["iluminancia_atendida"] else "NAO ATENDE")
    )
    print(
        "Uniformidade: "
        + ("ATENDE" if avaliacao["uniformidade_atendida"] else "NAO ATENDE")
    )

    print("\nResultado indicativo:", avaliacao["resultado_indicativo"])
    print("Nao avaliados:", ", ".join(avaliacao["criterios_nao_avaliados"]))

print("\nObservacao: esta e uma avaliacao indicativa, nao uma verificacao")
print("completa de conformidade normativa.")
