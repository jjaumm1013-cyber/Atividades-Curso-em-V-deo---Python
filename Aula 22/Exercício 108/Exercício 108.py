"""
Adapte o código do desafio 107, criando uma função adicional chamada moeda() que consiga mostrar os valores com um valor monetário formatado.
"""

import moeda


valor = float (input ("Informe um preço qualquer: R$ "))
porcentagem = int (input ("Informe um valor (em %) para aumento e diminuição do preço informado anteriormente: "))

metade = moeda.metade(valor)
dobro = moeda.dobro(valor)
aumentar = moeda.aumentar(porcentagem, valor)
diminuir = moeda.diminuir(porcentagem, valor)

print (f'A metade de {moeda.moeda(valor)} é {moeda.moeda(metade)}.')
print (f'O dobro de {moeda.moeda(valor)} é {moeda.moeda(dobro)}.')
print (f'Aumentando {porcentagem}%, temos R$ {moeda.moeda(aumentar)}.')
print (f'Diminuindo {porcentagem}%, temos R$ {moeda.moeda(diminuir)}.')