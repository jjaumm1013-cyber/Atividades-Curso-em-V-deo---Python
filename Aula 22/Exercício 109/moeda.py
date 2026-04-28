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