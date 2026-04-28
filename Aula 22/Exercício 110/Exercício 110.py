"""
Adicione ao módulo moeda.py criado nos desafios anteriores, uma função chamada resumo(), que mostre na tela algumas informações geradas pelas funções que já temos no módulo criado até aqui.
"""

import moeda

valor = float (input ("Informe um preço qualquer: R$ "))
aumento = int (input ("Informe um valor (em %) para aumento do preço informado anteriormente: "))
diminuição = int (input ("Informe um valor (em %) para diminuição do preço informado anteriormente: "))
formatação = str (input ("Deseja inserir a formatação para dinheiro? [S/N] ")).strip().upper()
while formatação not in "SN":
    print ("Comando não identificado! Tente novamente.")
    formatação = str (input ("Deseja inserir a formatação para dinheiro? [S/N] ")).strip().upper()
if formatação == "S":
    formatação = True
else:
    formatação = False

resumo = moeda.resumo(valor, aumento, diminuição, formatação)


