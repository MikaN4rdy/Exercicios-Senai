class Aluno: 
    def __init__(self, nome, idade, peso_kg, mensalidade):
        self.__nome = ""
        self.__idade = 0
        self.__peso_kg = 0.0
        self.__mensalidade = 0.0
        self.set_nome(nome)
        self.set_idade(idade)
        self.set_peso_kg(peso_kg)
        self.set_mensalidade(mensalidade) 


    def get_nome(self):
        return self.__nome


    def get_idade(self):
        return self.__idade


    def get_peso_kg(self):
        return self.__peso_kg


    def get_mensalidade(self):
        return self.__mensalidade


    def set_nome(self, nome):
        if len(nome) >= 3 and len(nome) <= 80:
            self.__nome = nome
        else:
            print("Nome fora do escopo, Operação cancelada")


    def set_idade(self, idade):
        if idade > 14 and idade <= 80:
            self.__idade = idade
        else:
            print("Idade inválida")


    def set_peso_kg(self, peso_kg):
        if peso_kg > 0:
            self.__peso_kg = peso_kg
        else:
            print("Peso inválido")


    def set_mensalidade(self, mensalidade):
        if mensalidade > 0:
         self.__mensalidade = mensalidade
        else:
            print("Valor inválido")


    def exibir(self):
        print(f"Nome: {self.get_nome()}")
        print(f"Idade: {self.get_idade()}")
        print(f"Peso: {self.get_peso_kg()}")
        print(f"Mensalidade: {self.get_mensalidade()}")