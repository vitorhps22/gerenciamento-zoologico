#fazer uma fuunção que gere ids automaticos (podendo ser iguais aos de outras listas mas diferentes entre si devido ao arquivo que pertence)
# lembrar de converter os ids para inteiro antes de pegar o máximo para o id ser inteiro assim como pedido
def gerar_id(lista_objetos):
    if not lista_objetos:
        return "0001"   
    maior = max(int(obj.pegar_id()) for obj in lista_objetos)
    return str(maior + 1).zfill(4)  #zfill adiciona zeros antes do numero !!!
