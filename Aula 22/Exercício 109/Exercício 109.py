"""
Modifique as funções que foram criadas no desafio 107 para que elas aceitem um parâmetro a mais, informando se o valor retornado por elas vai ser ou não formatado pela função moeda(), desenvolvida no desafio 108.
"""
import moeda

valor = float (input ("Informe um preço qualquer: R$ "))
porcentagem = int (input ("Informe um valor (em %) para aumento e diminuição do preço informado anteriormente: "))
formatação = str (input ("Deseja inserir a formatação para dinheiro? [S/N] ")).strip().upper()
while formatação not in "SN":
    print ("Comando não identificado! Tente novamente.")
    formatação = str (input ("Deseja inserir a formatação para dinheiro? [S/N] ")).strip().upper()
if formatação == "S":
    formatação = True
else:
    formatação = False

metade = moeda.metade(valor, formatação)
dobro = moeda.dobro(valor, formatação)
aumentar = moeda.aumentar(porcentagem, valor, formatação)
diminuir = moeda.diminuir(porcentagem, valor, formatação)

print (f'A metade de {moeda.moeda(valor)} é {metade}.')
print (f'O dobro de {moeda.moeda(valor)} é {dobro}.')
print (f'Aumentando {porcentagem}%, temos {(aumentar)}.')
print (f'Diminuindo {porcentagem}%, temos {(diminuir)}.')