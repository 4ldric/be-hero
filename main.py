import random
# Estrutura inicial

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
    
    # Metodos de ataque e recebimento de dano
    def receber_dano(self, dano):
        self.__vida -= dano
        if self.__vida < 0:
            self.__vida = 0


    def atacar(self, alvo):
        dano = random.randint(self.get_nivel() * 2, self.get_nivel() * 4)
        alvo.receber_dano(dano)
        print(f"\n{self.get_nome()} atacou {alvo.get_nome()} e causou {dano} de dano!")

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

    def ataque_especial(self, alvo):
        dano = random.randint(self.get_nivel() * 5, self.get_nivel() * 8)
        alvo.receber_dano(dano)
        print(f"\n{self.get_nome()} usou a habilidade {self.get_habilidade()} em {alvo.get_nome()} e causou {dano} de dano!")

class Inimigo(Personagem):
    def __init__(self, nome, vida, nivel, tipo):
        super().__init__(nome, vida, nivel)
        self.__tipo = tipo

    def get_tipo(self):
        return self.__tipo

    # Retornando atributo especifico do inimigo (polimorfismo)
    def exibir_detalhes(self):
        return f"{super().exibir_detalhes()}\nTipo: {self.get_tipo()}\n"


# Criando o orquestrador de combate
class Jogo:
    def __init__(self):
        self.heroi = Heroi("pool", 100, 5, "super força")
        self.inimigo = Inimigo("Morcegao", 50, 2, "voador")

    def iniciar_combate(self):
        print("Iniciando batalha\n")
        self.heroi.exibir_detalhes()
        self.inimigo.exibir_detalhes()

        while self.heroi.get_vida() > 0 and self.inimigo.get_vida() > 0:
            print("\n== Detalhes dos Personagens ==\n")
            print(self.heroi.exibir_detalhes())
            print(self.inimigo.exibir_detalhes())

            input("Pressione Enter para atacar...")
            escolha = input(
                """
    === Habilidades ===
» [1]. Ataque Normal
» [2]. Ataque Especial

Escolha uma opção: """)

            if escolha == "1":
                self.heroi.atacar(self.inimigo)
            elif escolha == "2":
                self.heroi.ataque_especial(self.inimigo)
            else:
                print("Escolha uma opção valida!")

            # condição para que o inimigo ataque no seu turno
            if self.inimigo.get_vida() > 0:
                self.inimigo.atacar(self.heroi)
        # Condição para quando encerrar a batalha
        if self.heroi.get_vida() > 0:
            print("\nParabens, você venceu a batalha!")
        else:
            print("\nVocê foi derrotado!!")
# Criando instancia para iniciar o jogo
jogo = Jogo()
jogo.iniciar_combate()
