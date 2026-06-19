def normalizacao_min_max(valor, valor_min, valor_max):
    
    #objetivo: transformar um valor para uma faixa entre 0 e 1
    #para que é utilizada: pegar variáveis de tamanhos diferentes e deixá-las na mesma ordem de grandeza
    
    normalizacao = (valor - valor_min)/(valor_max - valor_min)

    print(normalizacao)


normalizacao_min_max(5, 0, 10)








    




