"""
Crie um pacote chamado utilidadesCeV que tenha dois módulos internos chamados moeda e dado.
Transfira todas as funções utilizados nos desafios 107, 108 e 109 para o primeiro pacote e mantenha tudo funcionando.
"""

from UtilicadesCeV import moeda, dados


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

resumo2 = dados.resumo(valor, aumento, diminuição, formatação)