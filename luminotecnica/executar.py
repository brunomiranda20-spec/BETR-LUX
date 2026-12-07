from luminotecnica.interpretacao import interpretar_solicitacao
from luminotecnica.comportamentos import criar_arvore_avaliacao


def executar_avaliacao(comando):
    print("\n====================================")
    print("          SISTEMA BETR-LUX")
    print("====================================")

    print("\nInterpretando solicitação com Gemini...")

    dados = interpretar_solicitacao(comando)

    print("\nAMBIENTE:", dados.get("ambiente", "Não identificado"))
    print("ATIVIDADE:", dados.get("atividade", "Não identificada"))
    print("MEDIÇÕES:", dados["medicoes_lux"])

    print("\nExecutando planejamento luminotécnico...")

    arvore = criar_arvore_avaliacao(dados["medicoes_lux"])
    arvore.tick()

    print("\nSTATUS FINAL:", arvore.root.status.name)
    print("====================================\n")


def main():
    print("BETR-LUX - Avaliação luminotécnica inteligente")
    print("Digite 'sair' para encerrar.\n")

    while True:
        comando = input("Solicitação: ").strip()

        if comando.lower() == "sair":
            print("Encerrando BETR-LUX.")
            break

        if not comando:
            continue

        try:
            executar_avaliacao(comando)
        except Exception as erro:
            print("\nNão foi possível concluir a avaliação:", erro)


if __name__ == "__main__":
    main()
