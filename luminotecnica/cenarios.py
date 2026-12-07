from luminotecnica.comportamentos import criar_arvore_avaliacao

cenarios = {
    "A - Iluminacao uniforme": [330, 340, 350, 335, 345],
    "B - Baixa iluminancia": [80, 90, 75, 85, 95],
    "C - Iluminacao heterogenea": [100, 180, 300, 450, 600]
}

for nome, medicoes in cenarios.items():
    print("\n" + "=" * 50)
    print(nome)
    print("=" * 50)

    arvore = criar_arvore_avaliacao(medicoes)
    arvore.tick()

    print("\nStatus:", arvore.root.status.name)
