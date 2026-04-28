"""
Crie um pequeno sistema modularizado que permita cadastrar pessoas pelo seu nome e idade em um arquivo de texto simples.
O sistema só vai ter 2 opções: cadastrar uma nova pessoa e listar todas as pessoas cadastradas.
"""

#FUNÇÕES IMPORTADAS
import funções
import time
import json
import os

#BANCO DE DADOS ORIGINAL:
json_string = """
{
    "cadastros":[
        {"nome": "João Pedro", "idade": 26},
        {"nome": "Ana Verena", "idade": 49},
        {"nome": "Julha Pereira", "idade": 25}
    ]
}
"""
#BANCO DE DADOS APÓS A PRIMEIRA ALTERAÇÃO
if os.path.exists('cadastros.json'):
    with open('cadastros.json', 'r', encoding='utf-8') as arquivo:
        dados = json.load(arquivo)
else:
    dados = json.loads(json_string)

#APLICATIVO PRINCIPAL
funções.título ("Bem vindo!")

while True:
    funções.título ("Menu Principal")
    print ("[ 1 ] Ver pessoas cadastradas")
    print ("[ 2 ] iniciar novo cadastro")
    print ("[ 3 ] Sair do programa")
    print ("")
    opção_escolhida = funções.opção("Informe um dos número acima: ")
#OPÇÃO 1: LISTAGEM DOS NOMES CADASTRADOS
    if opção_escolhida == 1:
        funções.registros(dados)
        time.sleep (1)
        print ("retornando ao menu anterior...")
        time.sleep (1)
#OPÇÃO 2: CADASTRO DE NOVOS NOMES
    if opção_escolhida == 2:
        funções.cadastros(dados)
        
#OPÇÃO 3: SAIR DO PROGRAMA    
    if opção_escolhida == 3:
        print ("Guardando informações, aguarde...")
        time.sleep (1)
        print ("Informações guardadas! Volte sempre!")
        time.sleep (1)
        with open('cadastros.json', 'w', encoding='utf-8') as arquivo:
            json.dump(dados, arquivo, indent=4, ensure_ascii=False)
        break
    
