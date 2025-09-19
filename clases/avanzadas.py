import math
class Operaciones:
    def __init__(self, base, exponente):
        self.base = base
        self.exponente = exponente

    def potencia(self):
        return self.base ** self.exponente

    def raiz(self):
        if self.exponente == 0:
            return "No se puede calcular raíz con exponente 0"
        return math.pow(self.base,1 / self.exponente)

    