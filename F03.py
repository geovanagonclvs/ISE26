def remover_duplicatas(numero_um, numero_dois, numero_tres, numero_quatro):

    lista = [numero_um, numero_dois, numero_tres, numero_quatro]

    # utilizamos a função list para manter os valores em uma lista.
    removendo_duplicatadas = list(dict.fromkeys(lista))

    print(removendo_duplicatadas)

remover_duplicatas(2, 1, 2, 5)
