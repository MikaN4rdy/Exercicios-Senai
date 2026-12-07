
from datetime import date


class Produto:

    def __init__(self, nome, preco, estoque):
        self.__nome = nome
        self.__preco = preco
        self.__estoque = estoque

    def get_nome(self):
        return self.__nome

    def get_preco(self):
        return self.__preco

    def get_estoque(self):
        return self.__estoque

    def set_preco(self, valor):
        if valor >= 0:
            self.__preco = valor
        else:
            print("Preço não pode ser negativo. Operação ignorada.")

    def set_estoque(self, valor2):
        if valor2 >= 0:
            self.__estoque = valor2
        else:
            print("Estoque não pode ser negativo. Operação ignorada.")

    def exibir(self):
        print(f"Nome: {self.__nome}")
        print(f"Preço: R$ {self.__preco}")
        print(f"Estoque: {self.__estoque}")


class ProdutoPerecivel(Produto):

    def __init__(self, nome, preco, estoque, data_validade):
        super().__init__(nome, preco, estoque)
        self.__validade = data_validade

    def get_data_validade(self):
        return self.__validade

    def set_data_validade(self, data):
        if isinstance(data, date):
            self.__validade = data
        else:
            print("Data de validade deve ser um objeto date.")

    def esta_vencido(self):
        return date.today() > self.__validade

    def exibir(self):
        super().exibir()

        print(f"Validade: {self.__validade}")

        status = "VENCIDO" if self.esta_vencido() else "No prazo"
        print(f"Status: {status}")


# Criando um produto normal
p = Produto("Notebook", 1000, 50)

print("--- PRODUTO NORMAL ---")
p.exibir()


# Criando um produto perecível
pp1 = ProdutoPerecivel("Macarrão", 55, 10, date(2026, 10, 20))

print("\n--- PRODUTO PERECÍVEL ---")
pp1.exibir()

class ProdutoEletronico(Produto):
    def __init__(self, nome, preco, estoque, garantia_meses):
        super().__init__(nome, preco, estoque)
        self.__garantia = garantia_meses
    def get_garantia_meses(self):
        return self.__garantia

    def set_garantia_meses(self, meses):
        if meses >= 0:
            self.__garantia = meses
            print(f"Esse produto tem: {self.get__garantia} de garantia")
        else:
            print("Garantia inválida")
    def exibir(self):
        super().exibir()
        print(f"Garantia: {self.get_garantia_meses()} meses")


Tv = ProdutoEletronico("Televisão 45 polegadas", 2000, 50, 5)
Tv.exibir()