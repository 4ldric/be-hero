# Estrutura inicial
from os import get_inheritable


class Personagem():
    def __init__(self, nome, vida, nivel):
        self.__nome = nome
        self.__vida = vida
        self.__nivel = nivel

    # Retornando os atributos privados
    def get_nome(self):
        return self.__nome

    def get_vida(self):
        return self.__vida

    def get_nivel(self):
        return self.__nivel

    # Retornando os atributos dos personagens para exibição
    def exibir_detalhes(self):
        return f"Nome: {self.get_nome()}\nVida: {self.get_vida()}\nNivel: {self.get_nivel()}"

# criando a estrutura de personagens
class Heroi(Personagem):
    def __init__(self, nome, vida, nivel, habilidade):
        super().__init__(nome, vida, nivel)
        self.__habilidade = habilidade

    def get_habilidade(self):
        return self.__habilidade

    # Retornando atributo especifico do heroi (polimorfismo)
    def exibir_detalhes(self):
        return f"{super().exibir_detalhes()}\nHabilidade: {self.get_habilidade()}\n"

class Inimigo(Personagem):
    def __init__(self, nome, vida, nivel, tipo):
        super().__init__(nome, vida, nivel)
        self.__tipo = tipo

    def get_tipo(self):
        return self.__tipo

    # Retornando atributo especifico do inimigo (polimorfismo)
    def exibir_detalhes(self):
        return f"{super().exibir_detalhes()}\nTipo: {self.get_tipo()}\n"


heroi = Heroi("pool", 100, 5, "super força")
print(heroi.exibir_detalhes())
inimigo = Inimigo("Morcegao", 50, 2, "voador")
print(inimigo.exibir_detalhes())
