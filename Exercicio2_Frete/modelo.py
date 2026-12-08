class Frete:
    def __init__(self, distancia, peso):
        self.distancia = distancia
        self.peso = peso

    def ValorFrete(self):
        return self.distancia * self.peso * 0.01

    def ToString(self):
        return (
            f"Distância: {self.distancia} Km\n"
            f"Peso: {self.peso} Kg\n"
            f"Frete: R$ {self.ValorFrete():.2f}"
        )

    def __str__(self):
        return self.ToString()


class FreteExpresso(Frete):
    def __init__(self, distancia, peso, seguro):
        super().__init__(distancia, peso)
        self.seguro = seguro

    def ValorFrete(self):
        return super().ValorFrete() * 2 + self.seguro * 0.01

    def ToString(self):
        return (
            f"Distância: {self.distancia} Km\n"
            f"Peso: {self.peso} Kg\n"
            f"Seguro: R$ {self.seguro:.2f}\n"
            f"Frete expresso: R$ {self.ValorFrete():.2f}"
        )
