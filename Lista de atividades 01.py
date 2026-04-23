#Lista de atividades 01 Programação de soluções computacionais

"""
Observações:
01. "int" é utilizado antes do x e y para definir que são variáveis
02. É interessante digitar informações no início do código como: Autor, versão, data de edição, nome do arquivo, etc
03. "float" é utilizado para converter para números fracionados. Ex: 10.1, 12.6, 15,05, etc
04. "input" é utilizado quando o usuário deve inserir alguma informação
05. "print" é utilizado quando queremos mostrar um texto para o usuário
"""

# 1. Faça um Programa que mostre a mensagem "Alo mundo" na tela

nome = "Alo mundo"
print (nome)

# 2. Faça um Programa que peça um número e então mostre a mensagem: O número informado foi [número].

número = int (input ("informe o número: "))

print ("o número informado foi: ", número)

# 3. Faça um Programa que peça dois números e imprima a soma.

x = int (input ("informe o número: "))
y = int (input ("informe o número: "))

soma = x + y

print ("a soma dos dois números é: ", soma)

# 4. Faça um Programa que peça as 4 notas bimestrais e mostre a média.

nota1 = float (input("informe a primeira nota: "))
nota2 = float (input("informe a segunda nota: "))
nota3 = float (input("informe a terceira nota: "))
nota4 = float (input("informe a quarta nota: "))

média = ((nota1 + nota2 + nota3 + nota4)/4)

print ("a média é: ", média)

# 5. Faça um Programa que converta metros para centímetros.

metros = float (input("informe uma distância em metros: "))

centimetros = metros *100

print ("Sua medida em centímetros é: ", centimetros)

# 6. Faça um Programa que peça o raio de um círculo, calcule e mostre sua área.

raio = float (input("informe qual o raio do circulo: "))

area = raio * raio * 3.14

print("A área do círculo é equivalente a:", area)

# 7. Faça um Programa que calcule a área de um quadrado, em seguida mostre o dobro desta área para o usuário.

lado = float (input("Informe qual é a aresta do quadrado: "))

area = lado * lado
area2 = area * 2

print ("O dobro da área do quadrado é: ", area2)

# 8. Faça um Programa que pergunte quanto você ganha por hora e o número de horas trabalhadas no mês. Calcule e mostre o total do seu salário no referido mês.

hh = float (input("Informe qual o valor da sua hora trabalhada: "))
ht = float (input("Informe quantas horas você travalha por mês: "))

salario = ht * hh

print ("o valor do seu salário mensal é: ", salario)

# 9. Faça um Programa que peça a temperatura em graus Farenheit, transforme e mostre a temperatura em graus Celsius.

tf = float (input ("Informe um valor de temperatura em farenheit: "))

tc = 5/9 * (tf - 32)

print("A temperatura informada em graus Celsius equivale a: ", tc)

# 10. Faça um Programa que peça a temperatura em graus Celsius, transforme e mostre em graus Farenheit.

tc = float (input ("Informe um valor de temperatura em graus Celsius: "))

tf = (tc * 9/5) + 32

print("A temperatura informada em graus Celsius equivale a: ", tf)

# 11. Faça um Programa que peça 2 números inteiros e um número real. Calcule e mostre:
# a. o produto do dobro do primeiro com metade do segundo .
# b. a soma do triplo do primeiro com o terceiro.
# c. o terceiro elevado ao cubo.

x = int (input("Informe o primeiro número inteiro: "))
y = int (input("Informe o segundo número inteiro: "))
r = float (input("Informe um número real qualquer: "))

# Letra a
a = (2 * x) + (y / 2)
# Letra b
b = (3 * x) + r
# Letra c
c = r * r * r

print ("A resposta da letra A é", a)
print ("A resposta da letra B é", b)
print ("A resposta da letra C é", c)

# 12. Tendo como dados de entrada a altura de uma pessoa, construa um algoritmo que calcule seu peso ideal, usando a seguinte fórmula: (72.7*altura) - 58

altura = float (input("Informe sua altura em metros: "))

pi = (72.7 * altura) - 58

print ("Seu peso ideal, em quilos, é: ", pi)

# 13. Tendo como dados de entrada a altura e o sexo de uma pessoa, construa um algoritmo que calcule seu peso ideal, utilizando as seguintes fórmulas:
# a. Para homens: (72.7*h) - 58
# b. Para mulheres: (62.1*h) - 44.7 (h = altura)
# c. Peça o peso da pessoa e informe se ela está dentro, acima ou abaixo do peso.

altura = float (input("Informe, em metros, qual é a sua altura: "))
sexo = input("Informe qual é o seu sexo: ")

