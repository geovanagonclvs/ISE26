def remover_duplicatas(numero_um, numero_dois, numero_tres, numero_quatro):

    condicao = 1

    lista = []

    lista.append(numero_um)
    lista.append(numero_dois)
    lista.append(numero_tres)
    lista.append(numero_quatro)

    # utilizamos a função list para manter os valores em uma lista.
    removendo_duplicatadas = list(set(lista))

    return print(removendo_duplicatadas)

remover_duplicatas(2, 1, 2, 5)
