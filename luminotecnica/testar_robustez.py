from luminotecnica.comportamentos_normativos import criar_arvore_betr_lux

cenarios = {
    "A - Dados validos": [330, 340, 350, 335, 345],
    "B - Sem medicoes": [],
    "C - Medicao invalida": [330, -20, 350, 335, 345]
}

for nome, medicoes in cenarios.items():
    print("\n" + "=" * 55)
    print(nome)
    print("=" * 55)

    arvore = criar_arvore_betr_lux(medicoes)
    arvore.tick()

    print("\nStatus final:", arvore.root.status.name)
