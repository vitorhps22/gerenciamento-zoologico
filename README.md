# Gestão de Zoológico em Python

> Projeto final desenvolvido para a disciplina de Programação Orientada a Objetos, com foco em modelagem de domínio, organização de código e construção de uma aplicação funcional em linha de comando.

## Sobre o projeto

Este projeto simula um sistema de gestão de zoológico, permitindo registrar e acompanhar animais, treinadores, administradores e atividades do dia a dia. A proposta foi transformar um problema de domínio real em uma solução prática, organizada e fácil de entender, reforçando conceitos fundamentais de programação orientada a objetos.

## Por que este projeto é relevante?

Além de representar um trabalho acadêmico, este projeto demonstra habilidades importantes para quem deseja crescer na área de tecnologia:

- Modelagem de problemas em soluções estruturadas
- Aplicação prática de conceitos de Programação Orientada a Objetos
- Organização modular e legibilidade do código
- Persistência de dados em arquivos CSV
- Desenvolvimento de uma interface interativa no terminal

## Funcionalidades principais

- Cadastro e listagem de animais
- Cadastro e listagem de treinadores
- Cadastro de administradores
- Vinculação entre treinadores e animais
- Registro de atividades como alimentação, tratamento, limpeza e banho de sol
- Visualização de atividades no modo administrador
- Armazenamento das informações em arquivos CSV

## Conceitos de POO aplicados

O projeto faz uso de pilares importantes da Programação Orientada a Objetos:

- Encapsulamento: uso de atributos privados com métodos de acesso
- Herança: criação de classes especializadas, como animais carnívoros e herbívoros
- Associação: relacionamento entre treinador e animal
- Modularização: separação em arquivos para entidades, serviços, persistência e interface

## Tecnologias utilizadas

- Python 3
- Arquivos CSV para persistência de dados
- Programação Orientada a Objetos
- Interface de linha de comando (CLI)

## Estrutura do projeto

- [main.py](main.py): ponto de entrada da aplicação
- [menu.py](menu.py): estrutura da interface de navegação
- [entidades.py](entidades.py): definição das classes do domínio
- [servicos.py](servicos.py): regras de negócio e operações principais
- [persistencia.py](persistencia.py): leitura e escrita dos dados em arquivos CSV
- [auxiliares.py](auxiliares.py): funções auxiliares do projeto

## Como executar

1. Clone o repositório
2. Acesse a pasta do projeto
3. Execute o comando abaixo:

```bash
python3 main.py
```

## Fluxo de uso

Ao iniciar o sistema, é possível:

- registrar animais e treinadores
- vincular treinadores a animais
- registrar atividades diárias
- acessar o painel administrativo para visualizar as ações registradas

## Destaques de desenvolvimento

Este projeto reforça competências como:

- transformar requisitos em modelos de classes
- construir soluções com estrutura organizada e previsível
- trabalhar com relações entre entidades do domínio
- implementar um produto funcional com foco em aprendizado prático

## Próximos passos

Algumas melhorias futuras que podem ser incorporadas:

- integração com banco de dados
- interface gráfica
- autenticação para administradores
- testes automatizados
- exportação de relatórios

