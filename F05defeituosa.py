def ordernar_lista_numerica_teste1(numero_um, numero_dois, numero_tres, numero_quatro):

    lista = [numero_um, numero_dois, numero_tres, numero_quatro]
   
    nova_lista = len(lista)
         
    print(nova_lista)


ordernar_lista_numerica_teste1(2, 3, 4, 5)

def ordenar_lista_numerica_teste2(numero_um, numero_dois, numero_tres, numero_quatro):

    lista = [numero_um, numero_dois, numero_tres, numero_quatro]

    nova_lista = list(set(lista))

    print(nova_lista)

ordenar_lista_numerica_teste2(2, 3, 4, 5)

def ordenar_lista_numerica_teste3(numero_um, numero_dois, numero_tres, numero_quatro):

    lista = [numero_um, numero_dois, numero_tres, numero_quatro]

    lista.sort(reverse=True)

    print(lista)

ordenar_lista_numerica_teste3(2, 3, 4, 5)





