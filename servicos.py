from entidades import Animal, Treinador, Carnivoro, Herbivoro, Administrador
from auxiliares import gerar_id
from persistencia import carregar_animais, salvar_animais, carregar_treinadores, salvar_treinadores, carregar_atividades, salvar_atividades, carregar_administradores, salvar_administradores, carregar_animais_treinadores, salvar_animais_treinadores, AnimalTreinador
from datetime import datetime

atividades = carregar_atividades()#carregar as atividades já salvas (correção de bug quando reiniciava 😢) 


# fazer a Função para registrar atividades (mudar aqui no caso de mudar as listas de atividades)
def registrar_atividade(tipo, treinador_nome, animal_nome, detalhes="", treinador_obj=None, animal_obj=None):
    if not treinador_nome or not animal_nome:
        print("Dados incompletos para registrar atividade")
        return None
        
    relacoes = carregar_animais_treinadores()
    vinculado = ""
    
    if treinador_obj and animal_obj:
        relacao = next((r for r in relacoes 
                       if r.pegar_treinador().pegar_id() == treinador_obj.pegar_id() 
                       and r.pegar_animal().pegar_id() == animal_obj.pegar_id()), None)
        
        if relacao:
            vinculado = "[VINCULADO]"
        else:
            vinculado = "[NAO VINCULADO]"
    
    atividade = {
        "data_hora": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "tipo": tipo,
        "treinador": treinador_nome,
        "animal": animal_nome,
        "detalhes": detalhes,
        "vinculado": vinculado
    }
    atividades.append(atividade)
    salvar_atividades(atividades)
    return atividade



def exibir_atividades_administrador():
    if not atividades:
        print("Nenhuma atividade registrada.")
        return
    
    print("\n=== Atividades Registradas ===")
    for i, atividade in enumerate(atividades, 1):
        vinculo = atividade.get('vinculado', '')
        print(f"{i}. [{atividade['data_hora']}] {atividade['treinador']} "
              f"{atividade['tipo']} {atividade['animal']} {atividade['detalhes']} {vinculo}")


#fazer as funções de registro praticamente iguais, mudando só o objeto que é criado

def registrar_animal():
    try:
        animais = carregar_animais()
        
        nome = input("Digite o nome do animal: ").strip()
        if not nome or nome.replace(" ", "").isnumeric():
            print("Nome deve conter texto valido")
            return
        
        especie_input = input("O animal e carnivoro ou herbivoro? (c/h): ").strip().lower()
        
        if especie_input == 'c':
            especie = 'carnivoro'
            animal = Carnivoro(gerar_id(animais), nome, especie)
        elif especie_input == 'h':
            especie = 'herbivoro'
            animal = Herbivoro(gerar_id(animais), nome, especie)
        else:
            print("Tipo invalido. Use 'c' para carnivoro e 'h' para herbivoro.")
            return

        animais.append(animal)
        salvar_animais(animais)
        print(f"Animal {nome} registrado com sucesso!")
        
    except Exception as e:
        print(f"Erro ao registrar animal: {e}")



def listar_animais():
    animais = carregar_animais()
    if not animais:
        print("Nenhum animal registrado.")
        return
    
    print("\n=== Animais Registrados ===")
    for animal in animais:
        print(f"ID: {animal.pegar_id()} | Nome: {animal.pegar_nome()} | Especie: {animal.pegar_especie()}")



def registrar_treinador():
    try:
        treinadores = carregar_treinadores()
        
        nome = input("Digite o nome do treinador: ").strip()
        if not nome or nome.replace(" ", "").isnumeric():
            print("Nome deve conter texto valido")
            return
            
        id_ = gerar_id(treinadores)
        treinador = Treinador(id_, nome)
        treinadores.append(treinador)
        salvar_treinadores(treinadores)
        
        print(f"Treinador {nome} (ID: {id_}) registrado com sucesso!")
        
    except Exception as e:
        print(f"Erro ao registrar treinador: {e}")



def listar_treinadores():
    treinadores = carregar_treinadores()
    if not treinadores:
        print("Nenhum treinador registrado.")
        return
    
    print("\n=== Treinadores Registrados ===")
    for t in treinadores:
        print(f"ID: {t.pegar_id()} | Nome: {t.pegar_nome()}")



def selecionar_treinador():
    treinadores = carregar_treinadores()
    if not treinadores:
        print("Nenhum treinador registrado.")
        return None
        
    listar_treinadores()
    id_t = input("Digite o ID do treinador: ").strip()
    treinador = next((t for t in treinadores if t.pegar_id() == id_t), None)
    
    if not treinador:
        print("Treinador nao encontrado.")
    return treinador



def selecionar_animal():
    animais = carregar_animais()
    if not animais:
        print("Nenhum animal registrado.")
        return None
        
    listar_animais()
    id_a = input("Digite o ID do animal: ").strip()
    animal = next((a for a in animais if a.pegar_id() == id_a), None)
    
    if not animal:
        print("Animal nao encontrado.")
    return animal



def alimentar_animal():
    treinadores = carregar_treinadores()
    animais = carregar_animais()

    if not treinadores:
        print("Nenhum treinador registrado.")
        return 
    if not animais:
        print("Nenhum animal registrado.")
        return

    treinador = selecionar_treinador()
    if not treinador:
        return
        
    animal = selecionar_animal()
    if not animal:
        return

    treinador.alimentar_animal(animal)
    registrar_atividade("alimentou", treinador.pegar_nome(), animal.pegar_nome(), 
                      f"({animal.pegar_especie()})", treinador, animal)



def tratar_animal():
    treinadores = carregar_treinadores()
    animais = carregar_animais()

    if not treinadores:
        print("Nenhum treinador registrado.")
        return 
    if not animais:
        print("Nenhum animal registrado.")
        return

    treinador = selecionar_treinador()
    if not treinador:
        return
        
    animal = selecionar_animal()
    if not animal:
        return

    treinador.tratar_animal(animal)
    registrar_atividade("tratou", treinador.pegar_nome(), animal.pegar_nome(), 
                      f"({animal.pegar_especie()})", treinador, animal)



def limpar_recinto():
    treinadores = carregar_treinadores()
    animais = carregar_animais()

    if not treinadores:
        print("Nenhum treinador registrado.")
        return
    if not animais:
        print("Nenhum animal registrado.")
        return
    
    treinador = selecionar_treinador()
    if not treinador:
        return
        
    animal = selecionar_animal()
    if not animal:
        return

    print(f"O treinador {treinador.pegar_nome()} limpou o recinto do animal {animal.pegar_nome()}.")
    registrar_atividade("limpou recinto do", treinador.pegar_nome(), animal.pegar_nome(), 
                      f"({animal.pegar_especie()})", treinador, animal)



def banho_de_sol():
    treinadores = carregar_treinadores()
    animais = carregar_animais()

    if not treinadores:
        print("Nenhum treinador registrado.")
        return
    if not animais:
        print("Nenhum animal registrado.")
        return
    
    treinador = selecionar_treinador()
    if not treinador:
        return
        
    animal = selecionar_animal()
    if not animal:
        return

    print(f"O treinador {treinador.pegar_nome()} levou o animal {animal.pegar_nome()} para banho de sol.")
    registrar_atividade("deu banho de sol no", treinador.pegar_nome(), animal.pegar_nome(), 
                      f"({animal.pegar_especie()})", treinador, animal)



def registrar_administrador():
    try:
        administradores = carregar_administradores()
        
        nome = input("Digite o nome do administrador: ").strip()
        if not nome or nome.replace(" ", "").isnumeric():
            print("Nome deve conter texto valido")
            return
            
        id_ = gerar_id(administradores)
        administrador = Administrador(id_, nome)
        administradores.append(administrador)
        salvar_administradores(administradores)
        
        print(f"Administrador {nome} (ID: {id_}) registrado com sucesso!")
        
    except Exception as e:
        print(f"Erro ao registrar administrador: {e}")



def modo_administrador():
    administradores = carregar_administradores()
    
    if not administradores:
        print("Nenhum administrador registrado. Registre um administrador primeiro.")
        return
    
    print("\n=== Administradores Registrados ===")
    for admin in administradores:
        print(f"ID: {admin.pegar_id()} | Nome: {admin.pegar_nome()}")
    
    admin_id = input("Digite o seu ID de administrador: ").strip()
    
    admin = next((a for a in administradores if a.pegar_id() == admin_id), None)
    
    if not admin:
        print("Administrador nao encontrado.")
        return
    
    print(f"\n=== Modo Administrador - {admin.pegar_nome()} ===")
    
    while True:
        print("\nOpcoes do Administrador:")
        print("1. Exibir animais")
        print("2. Exibir treinadores")
        print("3. Exibir atividades")
        print("4. Listar vinculos animal-treinador")
        print("5. Voltar ao menu principal")
        
        opcao = input("Escolha uma opcao: ").strip()
        
        if opcao == "1":
            print("\nExibindo animais...")
            listar_animais()
        elif opcao == "2":
            print("\nExibindo treinadores...")
            listar_treinadores()
        elif opcao == "3":
            print("\nExibindo atividades...")
            exibir_atividades_administrador()
        elif opcao == "4":
            print("\nExibindo vinculos...")
            listar_animais_treinadores()
        elif opcao == "5":
            print("Saindo do modo administrador...")
            break
        else:
            print("Opcao invalida!")



def vincular_treinador_animal():
    treinadores = carregar_treinadores()
    animais = carregar_animais()
    relacoes = carregar_animais_treinadores()

    if not treinadores:
        print("Nenhum treinador registrado.")
        return
    if not animais:
        print("Nenhum animal registrado.")
        return

    treinador = selecionar_treinador()
    if not treinador:
        return
        
    animal = selecionar_animal()
    if not animal:
        return

    #para verificar se o vinculo já existe antes de criar um novo (permite que 1 treinador tenha varios animais e vice-versa)
    vinculo_existente = next((r for r in relacoes 
                             if r.pegar_animal().pegar_id() == animal.pegar_id()
                             and r.pegar_treinador().pegar_id() == treinador.pegar_id()), None)
    
    if vinculo_existente:
        print("Este vinculo ja existe.")
        return

    rel = AnimalTreinador(treinador, animal)
    relacoes.append(rel)
    salvar_animais_treinadores(relacoes)
    print(f"Treinador {treinador.pegar_nome()} vinculado ao animal {animal.pegar_nome()}.")



def listar_animais_treinadores():
    relacoes = carregar_animais_treinadores()
    if not relacoes:
        print("Nenhum vinculo entre treinadores e animais encontrado.")
        return
    print("\n=== Relacoes Treinador e Animal ===")
    for rel in relacoes:
        rel.exibir_relacao()