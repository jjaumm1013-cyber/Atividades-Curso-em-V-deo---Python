"""
Crie um módulo moeda.py que tenha as funções incorporadas aumentar(), diminuir(), dobro() e metade().
Faça também um programa que importe esse módulo e use algumas dessas funções.
"""

import moeda

valor = float (input ("Informe um preço qualquer: R$ "))
porcentagem = int (input ("Informe um valor (em %) para aumento e diminuição do preço informado anteriormente: "))

metade = moeda.metade(valor)
dobro = moeda.dobro(valor)
aumentar = moeda.aumentar(porcentagem, valor)
diminuir = moeda.diminuir(porcentagem, valor)

print (f'A metade de R$ {valor:.2f} é R$ {metade:.2f}.')
print (f'O dobro de R$ {valor:.2f} é R$ {dobro:.2f}.')
print (f'Aumentando {porcentagem}%, temos R$ {aumentar:.2f}.')
print (f'Diminuindo {porcentagem}%, temos R$ {diminuir:.2f}.')