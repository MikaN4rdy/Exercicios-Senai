class Conta:
    def __init__(self, titular, saldo):
        self.__titular = ""
        self.__saldo = 0.0
        self.set_titular(titular)
        self.set_saldo(saldo)

    def get_titular(self):
        return self.__titular

    def get_saldo(self):
        return self.__saldo


    def depositar(self, valor):
        if valor > 0:
            self.__saldo += valor
            print(f"Depósito de R${valor} realizado com sucesso!")
        else:
            print("Valor de depósito inválido!")

class ContaCorrente(Conta):

    def __init__(self, titular, saldo, limite):
        super().__init(titular, saldo)
        self.__limite = 0.0
        self._set_limite(limite)   

    def get_limite(self):
        return self.__limite

    def set_limite(self, valor):
        if valor >= 0:
            self.__limite = valor

        else:
            print("Saldo não pode ser negativo. Operação ignorada.")

    def sacar(self, valor):
        if self.limite >= valor:
           self.limite = self.limite - valor 
           print("Saque realizado com sucesso!")

        else:

            print("Limite insuficiente!")

    def extrato(self):
        super().extrato()
        print(f"O limite da conta é: {self.get_limite()}")


class ContaPoupanca(Conta):
    def __init__(self, titular, saldo, taxa_rendimento):
        super().__init__(titular, saldo)
        self.__taxa_rendimento = 0.0
        self.set_taxa_rendimento(taxa_rendimento)

    def get_taxa_rendimento(self):
        return self.__taxa_rendimento

    def set_taxa_rendimento(self, taxa):
        if 0.1 <= taxa <= 5.0:
            self.__taxa_rendimento = taxa
        else:
            print("Taxa de rendimento inválida!")

    def render(self):
        rendimento = self.get_saldo() * (self.__taxa_rendimento / 100)
        self.set_saldo(self.get_saldo() + rendimento)
        print("Rendimento aplicado com sucesso!")

    def extrato(self):
        super().extrato()
        print(f"Taxa de rendimento: {self.__taxa_rendimento}%")