#classe pai
class Animal:
    def __init__(self,nome,idade):
        self.__nome=nome
        self.__idade=idade

    def apresentar(self):
        print("Olá meu nome é %s e tenho %d anos" % (self.__nome, self.__idade))

    def get_nome(self):
        return self.__nome
    
    def get_idade(self):
        return self.__idade
    
    def set_nome(self, novo_nome):
        self.__nome= novo_nome

    def set_idade(self, nova_idade):
        self.__idade= nova_idade

#Classes filhas
class Cachorro(Animal):
    def __init__(self, nome, idade, raca):
        super().__init__(nome,idade)
        self.__raca = raca

    def latir(self):
        print("Au au")

    def get_raca(self):
        return self.__raca
    
    def set_raca(self, nova_raca):
        self.__raca= nova_raca

class Gato(Animal):
    def __init__(self, nome, idade,cor):
        super().__init__(nome,idade)
        self.__cor= cor

    def miar(self):
        print("Miau")

    def get_cor(self):
        return self.__cor
    
    def set_cor(self, nova_cor):
        self.__cor= nova_cor

class Raposa(Animal):
    def __init__(self, nome, idade, habitat):
        super().__init__(nome, idade)
        self.__habitat= habitat

    def som(self):
        print("Rin-ding-ding!")

    def set_habitat(self):
        return self.__habitat
    
    def get_habitat(self, novo_habitat):
        self.__habitat= novo_habitat

#classe pai
class Selvagens:
    def __init__(self, nome, idade, peso):
        self.__nome= nome
        self.__idade= idade
        self.__peso= peso

    def apresentar(self):
        print("Sou um animal selvagem chamado %s"%self.__nome)

    def rugir(self):
        print("Rodar!")

    def get_nome(self):
        return self.__nome
    
    def get_idade(self):
        return self.__idade
    
    def get_peso(self):
        return self.__peso
    
    def set_nome(self, nome):
        set.__nome= nome

    def set_idade(self, idade):
        set.__idade= idade

    def set_peso(self, peso):
        set.__peso= peso

        
#classe filha
class Tigre(Selvagens):
    def __int__(self, nome, idade, peso, habitat):
        super().__init__(nome, idade, peso)
        self.__habitat= habitat

    def cacar(self):
        print("O tigre está caçando!")

    def get_habitat(self):
        return self.__habitat
    
    def set_habitat(self, habitat):
        set.__habitat= habitat


a=Animal("Hulk", 5)
c1= Cachorro("Rex", 3, "Vira lata")
g1= Gato("Mini", 7, "Branco")
r1= Raposa("Foxy",3,"Floresta")
t1= Tigre("Max",5,"Zoologico")

a.apresentar()
c1.apresentar()
g1.apresentar()
r1.apresentar()
t1.apresentar()
t1.rugir()
t1.cacar()
c1.latir()
g1.miar()
r1.som()
a.set_nome("Max")
print(a.get_nome())
c1.set_idade(3)
print(g1.get_nome())
g1.set_nome("Lua")
print(g1.get_nome())
print(t1.set_nome())
print(t1.get_idade())
print(t1.get_peso())
print(t1.get_habitat())
