def ler_positivo(mensagem):
    while True:
        try:
            numero = float(input(mensagem))
            if numero > 0:
                return numero
            print("Digite um valor maior que zero.")
        except ValueError:
            print("Digite um número válido.")


def menu():
    print("\n1 - Retângulo\n2 - Quadrado\n0 - Sair")
    return input("Opção: ")


def mostrar(titulo, objeto):
    print(f"\n--- {titulo} ---")
    print(objeto)
