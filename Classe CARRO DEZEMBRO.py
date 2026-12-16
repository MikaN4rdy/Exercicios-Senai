class Carro:
    def __init__(self, marca, modelo, consumo):
        self.marca = marca
        self.modelo = modelo
        self.velocidade = 0
        self.consumo = consumo


    def acelerar(self, valor):
        if valor > 0:
            self.velocidade += valor
            print(f"Acelerando... Velocidade atual: {self.velocidade} km/h")
        else:
            print("Valor de aceleração inválido!")


    def freiar(self, valor):
        if valor > 0:
            self.velocidade = max(0, self.velocidade - valor)
            print(f"Freando... Velocidade atual: {self.velocidade} km/h")
        else:
            print("Valor de frenagem inválido!")




class CarroAutomatico(Carro):
    def __init__(self, marca, modelo, consumo):
        super().__init__(marca, modelo, consumo)


        self.consumo *= 1.20
        self.marcha = "P"


    def trocar_marcha(self, nova_marcha):
        marchas_validas = ["P", "R", "N", "D"]


        if nova_marcha not in marchas_validas:
            print("Marcha inválida!")
            return


        if self.velocidade > 0 and nova_marcha in ["P", "R"]:
            print("Não é possível selecionar P ou R com o carro em movimento!")
            return


        self.marcha = nova_marcha
        print(f"Marcha alterada para: {self.marcha}")




# Criando um carro automático
carro1 = CarroAutomatico("Toyota", "Corolla", 10)


# Exibindo informações
print("Marca:", carro1.marca)
print("Modelo:", carro1.modelo)
print("Consumo:", carro1.consumo)
print("Velocidade:", carro1.velocidade)
print("Marcha:", carro1.marcha)


# Testando os métodos
carro1.trocar_marcha("D")
carro1.acelerar(50)
carro1.freiar(20)
carro1.freiar(50)
carro1.trocar_marcha("P")