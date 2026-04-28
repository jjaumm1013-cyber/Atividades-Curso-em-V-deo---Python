
def leiaint(msg):
    while True:
        try:    
            n = int (input(msg))
        except (ValueError, TypeError):
            print ("ERRO: por favor, digite um número inteiro válido.")
            continue
        except (KeyboardInterrupt):
            print ("O usuário preferiu não informar os dados!")
            continue
        else:
            print (f"O número inserido foi {n}.")    
        if isinstance (n, int):
            print ("Volte sempre!")
            break
        
def leiafloat(msg):
    while True:
        try:    
            n = float (input(msg))
        except (ValueError, TypeError):
            print ("ERRO: por favor, digite um número inteiro válido.")
            continue
        except (KeyboardInterrupt):
            print ("O usuário preferiu não informar os dados!")
            continue
        else:
            print (f"O número inserido foi {n}.")    
        if isinstance (n, float):
            print ("Volte sempre!")
            break

