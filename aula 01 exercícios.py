"""Observações:
01. "int" é utilizado antes do x e y para definir que são variáveis
02. É interessante digitar informações no início do código como: Autor, versão, data de edição, nome do arquivo, etc
03. "float" é utilizado para converter para números fracionados. Ex: 10.1, 12.6, 15,05, etc
04. "input" é utilizado quando o usuário deve inserir alguma informação
05. "print" é utilizado quando queremos mostrar um texto para o usuário
"""

#Comando para entrada de dados (INPUT)

nome = input ("Digite seu nome: ")
print (nome)

x = input ("Digite um valor para x: ")
y = input ("Digite um valor para y: ")
print ("O resultado de x + y é: ", int(x) + int(y))


"""
ESTAMOS USANDO O BLOCO DE COMANDO
#Autor: João Pedro Gonçalves
#Objetivo: Faça um programa que solicite quatro notas de um aluno e calcula a sua média
#Versão: 1.1
#Data: 24/02/2026
#Última modificação: 24/02/2026 
"""

#Comando de entradas para cálculo da média de notas de alunos

nome = input ("Digite o nome do aluno: ")
print (nome)

nota1 = float (input ("Digite a primeira nota: "))
nota2 = float (input ("Digite a segunda nota: "))
nota3 = float (input ("Digite a terceira nota: "))
nota4 = float (input ("Digite a quarta nota: "))

#Vamos primeiro realizar a soma das notas:

soma = nota1 + nota2 + nota3 + nota4

#Vamos agora tirar a média:

média = soma / 4

#Neste momento vamos informar a média para o usuário

print ("A média das notas é: ", média) 


"""
ESTAMOS USANDO O BLOCO DE COMANDO
#Autor: João Pedro Gonçalves
#Objetivo: Faça um programa que que pergunte ao usuário quanto ele ganha por hora e o número de horas trabalhadas no mês.
           Calcule e exiba na tela o total bruto do salário do mês.
#Versão: 1.1
#Data: 24/02/2026
#Última modificação: 24/02/2026 
"""



#Comando de entradas para do salário mensal do usuário

hh = int (input("Infome qual o valor da sua hora trabalhada: "))

ht = int (input ("Informe quantas horas você trabalha por mês: "))

salário = int (hh * ht)

print ("O seu salário mensal é: ", salário)

