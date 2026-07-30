import csv
from entidades import Carnivoro, Herbivoro, Treinador, Animal, Administrador, AnimalTreinador



#fazer as funçoes para carregar e guardar os dados de forma organizada
def carregar_animais(arquivo_csv='animais.csv'):
    animais = []
    try:
        with open(arquivo_csv, 'r', newline='', encoding='utf-8') as arquivo:
            leitor = csv.DictReader(arquivo)
            
            if not leitor.fieldnames or 'id' not in leitor.fieldnames:
                print("Arquivo de animais corrompido ou vazio")
                return animais
                
            for linha in leitor:
                if not all(k in linha for k in ['id', 'nome', 'especie']):
                    print("Linha incompleta no arquivo de animais, pulando...")
                    continue
                    
                id_ = linha['id']
                nome = linha['nome']
                especie = linha['especie']
                
                if not id_ or not nome or not especie:
                    print("Dados incompletos na linha, pulando...")
                    continue
                
                if especie == 'carnivoro':
                    animal = Carnivoro(id_, nome)
                elif especie == 'herbivoro':
                    animal = Herbivoro(id_, nome)
                else:
                    animal = Animal(id_, nome, especie)

                animais.append(animal)
    except FileNotFoundError:
        print("O arquivo de animais não encontrado ou não existe ainda . criando arquivo ...")
    except Exception as e:
        print(f"Erro ao carregar animais: {e}")
    return animais



def salvar_animais(animais, arquivo_csv='animais.csv'):
    try:
        with open(arquivo_csv, 'w', newline='', encoding='utf-8') as arquivo:
            campos = ['id', 'nome', 'especie']
            escritor = csv.DictWriter(arquivo, fieldnames=campos)
            
            escritor.writeheader()
            for animal in animais:
                escritor.writerow({
                    'id': animal.pegar_id(),
                    'nome': animal.pegar_nome(),
                    'especie': animal.pegar_especie()
                })
    except Exception as e:
        print(f"Erro ao salvar animais: {e}")



def carregar_treinadores(arquivo_csv='treinadores.csv'):
    treinadores = []
    try:
        with open(arquivo_csv, 'r', newline='', encoding='utf-8') as arquivo:
            leitor = csv.DictReader(arquivo)
            
            if not leitor.fieldnames or 'id' not in leitor.fieldnames:
                print("Arquivo de treinadores corrompido ou vazio")
                return treinadores
                
            for linha in leitor:
                if not all(k in linha for k in ['id', 'nome']):
                    print("Linha incompleta no arquivo de treinadores, pulando...")
                    continue
                    
                id_ = linha['id']
                nome = linha['nome']
                
                if not id_ or not nome:
                    print("Dados incompletos na linha, pulando...")
                    continue
                    
                treinador = Treinador(id_, nome)
                treinadores.append(treinador)
    except FileNotFoundError:
        print("Arquivo de treinadores não encontrado ou nao existe ainda. criando arquivo ...")
    except Exception as e:
        print(f"Erro ao carregar treinadores: {e}")
    return treinadores



def salvar_treinadores(treinadores, arquivo_csv='treinadores.csv'):
    try:
        with open(arquivo_csv, 'w', newline='', encoding='utf-8') as arquivo:
            campos = ['id', 'nome']
            escritor = csv.DictWriter(arquivo, fieldnames=campos)

            escritor.writeheader()
            for treinador in treinadores:
                escritor.writerow({
                    'id': treinador.pegar_id(),
                    'nome': treinador.pegar_nome()
                })
    except Exception as e:
        print(f"Erro ao salvar treinadores: {e}")



def salvar_atividades(atividades, arquivo_csv='atividades.csv'):
    try:
        with open(arquivo_csv, 'w', newline='', encoding='utf-8') as arquivo:
            campos = ['data_hora', 'tipo', 'treinador', 'animal', 'detalhes', 'vinculado']
            escritor = csv.DictWriter(arquivo, fieldnames=campos)
            escritor.writeheader()
            for atividade in atividades:
                escritor.writerow(atividade)
    except Exception as e:
        print(f"Erro ao salvar atividades: {e}")



def carregar_atividades(arquivo_csv='atividades.csv'):
    atividades = []
    try:
        with open(arquivo_csv, 'r', newline='', encoding='utf-8') as arquivo:
            leitor = csv.DictReader(arquivo)
            
            if not leitor.fieldnames:
                return atividades
                
            for linha in leitor:
                atividades.append(linha)
    except FileNotFoundError:
        print("O arquivo de atividades não foi encontrado ou não existe ainda. criando novo ...")
    except Exception as e:
        print(f"Erro ao carregar atividades: {e}")
    return atividades



def carregar_administradores(arquivo_csv='administradores.csv'):
    administradores = []
    try:
        with open(arquivo_csv, 'r', newline='', encoding='utf-8') as arquivo:
            leitor = csv.DictReader(arquivo)
            
            if not leitor.fieldnames or 'id' not in leitor.fieldnames:
                print("Arquivo de administradores corrompido ou vazio")
                return administradores
                
            for linha in leitor:
                if not all(k in linha for k in ['id', 'nome']):
                    print("Linha incompleta no arquivo de administradores, pulando...")
                    continue
                    
                id_ = linha['id']
                nome = linha['nome']
                
                if not id_ or not nome:
                    print("Dados incompletos na linha, pulando...")
                    continue
                    
                administrador = Administrador(id_, nome)
                administradores.append(administrador)
    except FileNotFoundError:
        print("O arquivo de administradores não foi encontrado ou não existe ainda. criando novo ...")
    except Exception as e:
        print(f"Erro ao carregar administradores: {e}")
    return administradores



def salvar_administradores(administradores, arquivo_csv='administradores.csv'):
    try:
        with open(arquivo_csv, 'w', newline='', encoding='utf-8') as arquivo:
            campos = ['id', 'nome']
            escritor = csv.DictWriter(arquivo, fieldnames=campos)
            
            escritor.writeheader()
            for admin in administradores:
                escritor.writerow({
                    'id': admin.pegar_id(),
                    'nome': admin.pegar_nome()
                })
    except Exception as e:
        print(f"Erro ao salvar administradores: {e}")



def salvar_animais_treinadores(relacoes, arquivo_csv="animais_treinadores.csv"):
    try:
        with open(arquivo_csv, "w", newline="", encoding="utf-8") as arquivo:
            campos = ["id_treinador", "id_animal"]
            escritor = csv.DictWriter(arquivo, fieldnames=campos)
            escritor.writeheader()
            for rel in relacoes:
                escritor.writerow({
                    "id_treinador": rel.pegar_treinador().pegar_id(),
                    "id_animal": rel.pegar_animal().pegar_id()
                })
    except Exception as e:
        print(f"Erro ao salvar vinculos: {e}")



def carregar_animais_treinadores(arquivo_csv="animais_treinadores.csv"):
    relacoes = []
    try:
        with open(arquivo_csv, "r", newline="", encoding="utf-8") as arquivo:
            leitor = csv.DictReader(arquivo)
            
            if not leitor.fieldnames:
                return relacoes
                
            treinadores = carregar_treinadores()
            animais = carregar_animais()
            
            for linha in leitor:
                if not all(k in linha for k in ['id_treinador', 'id_animal']):
                    print("Linha incompleta no arquivo de vinculos, pulando...")
                    continue
                    
                t = next((x for x in treinadores if x.pegar_id() == linha["id_treinador"]), None)
                a = next((x for x in animais if x.pegar_id() == linha["id_animal"]), None)
                if t and a:
                    relacoes.append(AnimalTreinador(t, a))
    except FileNotFoundError:
        print("O arquivo de vinculos não foi encontrado ou não existe ainda. criando...")
    except Exception as e:
        print(f"Erro ao carregar vinculos: {e}")
    return relacoes