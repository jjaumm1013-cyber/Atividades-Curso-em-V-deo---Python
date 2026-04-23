# Aula 08

"""OBS: Existe uma livraria no site do Python com diversas livrariuas a serem utilizadas"""

#Primeira resolução:

import math

num = int(input("Digite um número: "))
raiz = math.sqrt(num)
print ("A raiz quadrada de {} é igual a {:.2f}".format (num , raiz))

#Segunda resolução:

from math import sqrt
num = int(input("Digite um número: "))
raiz = sqrt(num)
print ("A raiz quadrada de {} é igual a {:.2f}".format (num , raiz))


"""Desafio 16: Crie um programa que leia um número real qualquer pelo teclado e mostre na tela a sua porção inteira"""

# Primeira resolução: 

num = float (input ("Digite um número real qualquer: "))
print ("{:.0f}".format (num))

# Segunda resolução:

import math
num = float (input ("Digite um número real qualquer: "))
print (math.trunc (num))

# Terceira resolução:

from math import trunc
num = float (input ("Digite um número real qualquer: "))
print (trunc (num))

"""Desafio 17: Faça um programa que leia o comrpimento do cateto oposto e do cateto adjacente de um triângulo retângulo
   Calcule e mostre o comprimento adjacente da hipotenusa."""

# Primeira resolução:

co = float (input("Comprimento do cateto oposto: "))
ca = float (input("Comprimento do cateto adjacente: "))

hip = ((co ** 2 + ca ** 2) ** (1/2))

print ("A hipotenusa vai medir: ", hip)

# Segunda resolução

import math
co = float (input("Comprimento do cateto oposto: "))
ca = float (input("Comprimento do cateto adjacente: "))

hip = math.hypot (co, ca)

print ("A hipotenusa vai medir: ", hip)

"""Desafio 18: Faça um programa que leia um ângulo qualquer e mostre na tela o valor do seno, cosseno e tangente desse ângulo"""

import math

ang = int (input ("Informe um ângulo qualquer de 0 a 360´graus: "))
seno = math.radians(ang)
cosseno = math.radians(ang)
tangente = math.radians(ang)

print ("O seno de ângulo informado é: ",math.sin(seno))
print ("O cosseno de ângulo informado é: ",math.cos(cosseno))
print ("O tangente de ângulo informado é: ",math.tan(tangente))


"""Desafio 19: Um professor quer sortear um dos seus quatro alunos para apagar o quadro. Faça um programa que ajude ele,
   lendo o nome deles e escrevendo o nome do escolhido."""

from random import choice

aluno1 = str (input ("Insira o nome do primeiro aluno: "))
aluno2 = str (input ("Insira o nome do segundo aluno: "))
aluno3 = str (input ("Insira o nome do terceiro aluno: "))
aluno4 = str (input ("Insira o nome do quarto aluno: "))

list [aluno1 ,aluno2 , aluno3 ,aluno4]
ganhador = choice (list)

print ("O vencedor é: {}".format (ganhador))


"""Desafio 20: O mesmo professor do desafio anterior, quer sortear a ordem da apresentação dos alunos. Faça um programa que
   leia o nome dos quatro alunos e mostre a ordem sorteada."""

import random

n1 = len (str (input ("Primeiro aluno: ")))
n2 = len (str (input ("Segundo aluno: ")))
n3 = len (str (input ("Terceiro aluno: ")))
n4 = len (str (input ("Quarto aluno: ")))

list [n1 , n2 , n3 , n4]

print ("A ordem de apresentação será: ", random.shuffle(list))


"""Desafio 21: Faça um programa em Python que abra e reproduza o áudio de arquivo de MP3"""


