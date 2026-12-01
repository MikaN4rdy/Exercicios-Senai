class Circulo:
    def __init__(self, raio):
        self.raio = raio

    def calcular_area(self):
        self.area = 3.14 * self.raio ** 2

    def calcular_perimetro(self):
        return 2 * 3.14 * self.raio
    def exibir(self):
        print("Dados do Círculo: ")
        print(f"Raio: {self.raio}")
        print(f"Área: {self.area:.2f}")
        print(f"Perímetro:  {self.calcular_perimetro():.2f}")

circulo1 = Circulo(10)
circulo1.calcular_area()
circulo1.exibir()
