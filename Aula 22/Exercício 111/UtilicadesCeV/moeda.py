def metade (valor = 0, formato = False):
    
    met = valor / 2
    return met if formato is False else moeda(met)

def dobro(valor = 0, formato = False):
    dob = valor * 2
    return dob if formato is False else moeda(dob)

def aumentar(aumento = 0 ,valor = 0, formato = False):
    aum = (100 + aumento)/100
    res = valor * aum
    return res if formato is False else moeda (res)

def diminuir(diminuição = 0, valor = 0, formato = False):
    dim = (100 - diminuição)/100
    res = valor * dim
    return res if formato is False else moeda (res)

def moeda (valor = 0, moeda = "R$"):
    return f'{moeda} {valor:.2f}'.replace('.',',') 

def resumo (valor = 0, aumento = 10, redução = 5, formato = False):
    dobro (valor)
    metade (valor)
    aumentar (valor)
    diminuir (valor)
    print ("-" * 36)
    print ("RESUMO DO VALOR".center(36))
    print ("-" * 36)
    print (f'A metade de {moeda(valor)} é {metade(valor, formato)}.')
    print (f'O dobro de {moeda(valor)} é {dobro(valor, formato)}.')
    print (f'Aumentando {aumento}%, temos {aumentar(aumento, valor, formato)}.')
    print (f'Diminuindo {redução}%, temos {diminuir(redução, valor, formato)}.')