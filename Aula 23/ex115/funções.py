import time

#FUNÇÃO PARA TÍTULOS
def título(msg):
    print ("=" * (len(msg) + 4))
    print (f'  {msg}')
    print ("=" * (len(msg) + 4))


def opção (msg):
    while True:
        try:
            escolha = int (input (msg))
            if escolha in [1, 2, 3]:
                return (escolha)
            else:
                print ("ERRO: Comando não identificado! tente novamente.")
        except (ValueError, TypeError):
            print ("ERRO: por favor, digite um número inteiro válido.")
        except (KeyboardInterrupt):
            print ("O usuário preferiu não informar os dados! Tente novamente")


def registros (msg):
    título ("Opção 1 - Pessoas cadastradas")
    print ("Segue abaixo a listagem das pessoas cadastradas:")
    for pessoas in msg['cadastros']:
        print (f"Nome: {pessoas['nome']} / Idade: {pessoas['idade']} anos.")

def cadastros (msg):
    título("Opção 2 - Cadastros")
    novo_cadastro = {}
    novo_cadastro.clear()
    novo_cadastro['nome'] = str (input ("Informe o qual o nome da pessoa a ser cadastrado: ")).strip()
    while novo_cadastro['nome'].isnumeric():
        print ("ERRO: Você não pode digitar números no nome.")
        novo_cadastro['nome'] = str (input ("Informe o qual o nome da pessoa a ser cadastrado: ")).strip()
    while novo_cadastro['nome'] == "":
        print ("ERRO: O campo de 'Nome' deve ser preenchido.")
        novo_cadastro['nome'] = str (input ("Informe o qual o nome da pessoa a ser cadastrado: ")).strip()
    novo_cadastro['idade'] = (input ("Informe qual é a idade desta pessoa: "))
    while novo_cadastro['idade'].isalpha():
        print ("ERRO: Você não pode digitar letras no campo de Idade.")
        novo_cadastro['idade'] = (input ("Informe o qual a idade da pessoa a ser cadastrada: ")).strip()
    while novo_cadastro['idade'] == "":
        print ("ERRO: O campo de 'Idade' deve ser preenchido.")
        novo_cadastro['idade'] = (input ("Informe o qual a idade da pessoa a ser cadastrada: ")).strip()
    msg['cadastros'].append(novo_cadastro)
    print ("salvando informações...")
    time.sleep(1)
    print ("Informações salvas com sucesso!")