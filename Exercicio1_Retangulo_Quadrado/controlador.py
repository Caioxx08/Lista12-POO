from modelo import Retangulo, Quadrado
import visao


def executar():
    while True:
        opcao = visao.menu()

        if opcao == "1":
            base = visao.ler_positivo("Base: ")
            altura = visao.ler_positivo("Altura: ")
            visao.mostrar("RETÂNGULO", Retangulo(base, altura))
        elif opcao == "2":
            lado = visao.ler_positivo("Lado: ")
            visao.mostrar("QUADRADO", Quadrado(lado))
        elif opcao == "0":
            break
        else:
            print("Opção inválida.")
