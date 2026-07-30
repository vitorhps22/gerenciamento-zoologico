#fazer as classe dos animais, treinadores, administradores e alimentos
class Animal:
    def __init__(self, id_, nome, especie):
        self.__id = id_
        self.__nome = nome
        self.__especie = especie

    def pegar_id(self):
        return self.__id

    def pegar_nome(self):
        return self.__nome

    def pegar_especie(self):
        return self.__especie

    def alimentar(self):
        print(f"{self.__nome} esta sendo alimentado.")

    def tratar(self):
        print(f"{self.__nome} esta sendo tratado.")


class Carnivoro(Animal):
    def __init__(self, id_, nome, especie="carnivoro"):
        super().__init__(id_, nome, especie)


class Herbivoro(Animal):
    def __init__(self, id_, nome, especie="herbivoro"):
        super().__init__(id_, nome, especie)


class Alimento:
    def __init__(self, id_, nome):
        self.__id = id_
        self.__nome = nome

    def pegar_id(self):
        return self.__id

    def pegar_nome(self):
        return self.__nome


class Carnes(Alimento):
    pass


class Plantas(Alimento):
    pass


class Treinador:
    def __init__(self, id_, nome):
        self.__id = id_
        self.__nome = nome

    def pegar_id(self):
        return self.__id

    def pegar_nome(self):
        return self.__nome

    def alimentar_animal(self, animal):
        especie = animal.pegar_especie()

        if especie == "carnivoro":
            alimento = "carne"
        elif especie == "herbivoro":
            alimento = "plantas"
        else:
            alimento = "racao"

        print(f"O treinador {self.pegar_nome()} alimentou o animal {animal.pegar_nome()} ({especie}) com {alimento}.")

    def tratar_animal(self, animal):
        print(f"O treinador {self.pegar_nome()} tratou o animal {animal.pegar_nome()} ({animal.pegar_especie()}).")

    def dar_banho_de_sol(self, animal):
        print(f"O treinador {self.pegar_nome()} deu banho de sol no animal {animal.pegar_nome()} ({animal.pegar_especie()}).")


class Administrador:
    def __init__(self, id_, nome):
        self.__id = id_
        self.__nome = nome

    def pegar_id(self):
        return self.__id

    def pegar_nome(self):
        return self.__nome


# fazer a classe de associacao entre animal e treinador pedida na aula que o prof fez o diagrama
class AnimalTreinador:
    def __init__(self, treinador, animal):
        self.__treinador = treinador   
        self.__animal = animal         

    def pegar_treinador(self):
        return self.__treinador

    def pegar_animal(self):
        return self.__animal

    def exibir_relacao(self):
        print(
            f"O treinador {self.__treinador.pegar_nome()} "
            f" responsavel pelo animal {self.__animal.pegar_nome()} "
            f"({self.__animal.pegar_especie()})."
        )