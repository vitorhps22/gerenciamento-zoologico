from servicos import (
    registrar_animal, listar_animais,
    registrar_treinador, listar_treinadores,
    alimentar_animal, tratar_animal, limpar_recinto, banho_de_sol,
    exibir_atividades_administrador, registrar_administrador, modo_administrador,
    vincular_treinador_animal, listar_animais_treinadores
)
from persistencia import carregar_animais

#mudar aqui para as opções
class Menu:
    def __init__(self):
        self.opcoes = {
            "1": self.submenu_gerenciar_animais,
            "2": self.submenu_registros,
            "3": self.modo_administrador,
            "4": self.exit_program
        }
        self.animais = carregar_animais()
# apenas a exibição do menu
    def display_menu(self):
        print("\n===== Menu Zoologico =====")
        print("1. Gerenciar Animais")
        print("2. Registros")
        print("3. gerenciar como administrador")
        print("4. Sair")
# loop do menu
    def run(self):
        while True:
            self.display_menu()
            escolha = input("Escolha sua opcao: ").strip()
            
            if escolha in self.opcoes:
                self.opcoes[escolha]()
            else:
                print("Opcao invalida! Digite 1, 2, 3 ou 4")
#submenu apenas para o gerenciamento dos animais
    def submenu_gerenciar_animais(self):
        while True:
            print("\n=== Gerenciar Animais ===")
            print("1. Alimentar Animal")
            print("2. Tratar Animal")
            print("3. Limpar Recinto")
            print("4. Banho de Sol")
            print("5. Vincular Treinador-Animal")
            print("6. Voltar ao menu principal")
            
            escolha = input("Escolha sua opcao: ").strip()

            if escolha == "1":
                alimentar_animal()
            elif escolha == "2":
                tratar_animal()
            elif escolha == "3":
                limpar_recinto()
            elif escolha == "4":
                banho_de_sol()
            elif escolha == "5":
                vincular_treinador_animal()
            elif escolha == "6":
                break
            else:
                print("Opcao invalida! Digite um numero entre 1 e 6")


#submenu apenas para registrar treinadores e animais
    def submenu_registros(self):
        while True:
            print("\n=== Registros ===")
            print("1. Registrar Treinador")
            print("2. Registrar Animal")
            print("3. Registrar Administrador")
            print("4. Voltar ao menu principal")
            
            escolha = input("Escolha sua opcao: ").strip()

            if escolha == "1":
                registrar_treinador()
            elif escolha == "2":
                registrar_animal()
            elif escolha == "3":
                registrar_administrador()
            elif escolha == "4":
                break
            else:
                print("Opcao invalida! Digite um numero entre 1 e 4")
#submenu apenas para o modo administrador
    def modo_administrador(self):
        modo_administrador()

    def exit_program(self):
        print("Saindo do programa.")
        exit()