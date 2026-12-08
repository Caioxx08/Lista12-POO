from modelo import Esfera, Cubo
import visao


def executar():
    while True:
        opcao = visao.menu()

        if opcao == "1":
            raio = visao.ler_positivo("Raio da esfera: ")
            visao.mostrar("ESFERA", Esfera(raio))
        elif opcao == "2":
            lado = visao.ler_positivo("Lado do cubo: ")
            visao.mostrar("CUBO", Cubo(lado))
        elif opcao == "0":
            break
        else:
            print("Opção inválida.")
