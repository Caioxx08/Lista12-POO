import math
from abc import ABC, abstractmethod


class Figura3D(ABC):
    @abstractmethod
    def GetVolume(self):
        pass


class Esfera(Figura3D):
    def __init__(self, raio):
        self.raio = raio

    def GetVolume(self):
        return (4 / 3) * math.pi * self.raio ** 3

    def ToString(self):
        return (
            f"Raio: {self.raio}\n"
            f"Volume da esfera: {self.GetVolume():.2f}"
        )

    def __str__(self):
        return self.ToString()


class Cubo(Figura3D):
    def __init__(self, lado):
        self.lado = lado

    def GetVolume(self):
        return self.lado ** 3

    def ToString(self):
        return (
            f"Lado: {self.lado}\n"
            f"Volume do cubo: {self.GetVolume():.2f}"
        )

    def __str__(self):
        return self.ToString()
