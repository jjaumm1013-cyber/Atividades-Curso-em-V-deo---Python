def metade (valor = 0):
    met = valor / 2
    return met

def dobro(valor = 0):
    dob = valor * 2
    return dob

def aumentar(aumento = 0 ,valor = 0):
    aum = (100 + aumento)/100
    res = valor * aum
    return res 

def diminuir(diminuição = 0, valor = 0):
    dim = (100 - diminuição)/100
    res = valor * dim
    return res

def moeda (valor = 0, moeda = "R$"):
    return f'{moeda} {valor:.2f}'.replace('.',',') 