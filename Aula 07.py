# Aula 07

'''Desafio 05: Faça um programa que leia um número inteiro e mostre na
tela o seu sucessor e seu antecessor'''

x = int (input("Escreva um número inteiro qualquer: "))

print ("O número escolhido foi {}, o seu sucessor é {} e seu antecessor é {}".format(x , x+1 , x-1))

'''Desafio 06: Crie um algoritmo que leia um número e mostre o seu dobro, triplo e raiz quadrada'''

x = float (input("Escreva um número qualquer: "))

print ("O número escolhido foi {}, o seu dobro é {}, o seu triplo é {} e sua raiz quadrada é {}"
.format(x, x * 2, x * 3, x**0.5))


'''Desafio 07: Desenvolva um programa que leia as duas notas de um aluno, calcule e mostre a sua média'''

n1 = float (input ("Escreva o valor da primeira nota: "))
n2 = float (input ("Escreva o valor da segunda nota: "))

print ("A média deste aluno é {:.2f}".format((n1+n2)/2))


'''Desafio 08: Escreva um programa que leia um valor em metros e o exiba convertido em centímetros e milímetros'''

v1 = float (input ("Escreva um valor qualquer em metros: "))

print ("O seu valor em centímetros é {} e em milímetros é {}".format (v1 * 100, v1 * 1000))


'''Desafio 09: Faça um programa que leia um número inteiro qualquer e mostra na tela a sua tabuada'''

x = int (input("Escreva um número inteiro qualquer:"))

print ("A tabuada do número escolhido é a seguinte: ")
print ("{} x 1 = {}".format(x , x))
print ("{} x 2 = {}".format(x , x * 2))
print ("{} x 3 = {}".format(x , x * 3))
print ("{} x 4 = {}".format(x , x * 4))
print ("{} x 5 = {}".format(x , x * 5))
print ("{} x 6 = {}".format(x , x * 6))
print ("{} x 7 = {}".format(x , x * 7))
print ("{} x 8 = {}".format(x , x * 8))
print ("{} x 9 = {}".format(x , x * 9))
print ("{} x 10 = {}".format(x , x * 10))

''' desafio 10: Crie um programa que leia quanto dinheiro uma pessoa tem na carteira e mostre quantos dólares ela pode comprar
    Considere: US$ 1,00 = R$ 5,24'''

x = float (input("Informe qual é o valor em R$ que você tem em sua carteira: "))

print ("O valor informado convertido para US$ equivale a {:.2f}".format(x/5.24))


''' Desafio 11: Crie um programa que leia a largura e a altura de uma parede em metros, calcule sua área e a quantidade
de tinta necessária para pintá-la, sabendo que cada litro de tinta pinta 2m²'''

x = float (input("Informe qual é o valor, em metros, a largura da parede a ser pintada: "))
y = float (input("Informe qual é o valor, em metros, a altura da parede a ser pintada: "))

a = x * y

print("Para pintar esta parece serão necessários {:.2f} litros de tinta".format(a/2))


''' Desafio 12: Faça um algoritmo que leia o preço de um produto e mostre seu novo preço com 5% de desconto '''

x = float (input("Informe o valor original do produto: "))

print ("O valor do produto com 5"" % ""de desconto equivale a R$ {}".format(x*0.95))

''' Desafio 13: Faça um algoritmo que leia o salário de de um funcionário e mostre seu novo salário com 15% de aumento'''

x = float (input("Informe qual é o salário original do colaborador: "))

print ("O salário com aumento de 15"" % ""aplicado equivale a R$ {}".format(x * 1.15))