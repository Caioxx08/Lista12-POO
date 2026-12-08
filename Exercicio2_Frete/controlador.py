from modelo import Frete, FreteExpresso
import visao


def executar():
    while True:
        opcao = visao.menu()

        if opcao == "1":
            distancia = visao.ler_positivo("Distância em Km: ")
            peso = visao.ler_positivo("Peso em Kg: ")
            visao.mostrar("FRETE COMUM", Frete(distancia, peso))
        elif opcao == "2":
            distancia = visao.ler_positivo("Distância em Km: ")
            peso = visao.ler_positivo("Peso em Kg: ")
            seguro = visao.ler_positivo("Valor segurado em R$: ")
            visao.mostrar(
                "FRETE EXPRESSO",
                FreteExpresso(distancia, peso, seguro)
            )
        elif opcao == "0":
            break
        else:
            print("Opção inválida.")
