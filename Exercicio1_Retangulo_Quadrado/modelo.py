import math


class Retangulo:
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura

    def GetBase(self):
        return self.base

    def GetAltura(self):
        return self.altura

    def CalcArea(self):
        return self.base * self.altura

    def CalcDiagonal(self):
        return math.sqrt(self.base ** 2 + self.altura ** 2)

    def ToString(self):
        return (
            f"Base: {self.base}\n"
            f"Altura: {self.altura}\n"
            f"Área: {self.CalcArea():.2f}\n"
            f"Diagonal: {self.CalcDiagonal():.2f}"
        )

    def __str__(self):
        return self.ToString()


class Quadrado(Retangulo):
    def __init__(self, lado):
        super().__init__(lado, lado)

    def ToString(self):
        return (
            f"Lado: {self.base}\n"
            f"Área: {self.CalcArea():.2f}\n"
            f"Diagonal: {self.CalcDiagonal():.2f}"
        )
