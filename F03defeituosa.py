def remover_duplicatas_teste1(numero_um, numero_dois, numero_tres, numero_quatro):

    lista = []

    lista.append(numero_um)
    lista.append(numero_dois)
    lista.append(numero_tres)
    lista.append(numero_quatro)


    return print(lista)
    

remover_duplicatas_teste1(2,2, 6, 7)
print("-+-" *15)

def remover_duplicatas_teste2(numero_um, numero_dois, numero_tres, numero_quatro):

    lista = []
    lista.append(numero_um)
    lista.append(numero_dois)
    lista.append(numero_tres)
    lista.append(numero_quatro)

    lista = len(lista)

    return print(lista)


remover_duplicatas_teste2(1, 1, 2, 3)
print("-+-" *15)

def remover_duplicatas_teste3(numero_um, numero_dois, numero_tres, numero_quatro):

    lista = [numero_um, numero_dois, numero_tres, numero_quatro]

    lista_nova = list(set(lista))

    print(lista_nova)

remover_duplicatas_teste3(1, 1, 2, 3)





