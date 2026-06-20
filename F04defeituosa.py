def normalizacao_min_max_teste1(valor, valor_max, valor_min):
    
    normalizacao = (valor - valor_max)/(valor_max - valor_min)

    print(normalizacao)

normalizacao_min_max_teste1(2, 4, 5)

def normalizacao_min_max_teste2(valor, valor_min, valor_max):

    normalizacao = (valor + valor_max)/(valor_max + valor_min)

    print(normalizacao)

normalizacao_min_max_teste2(2, 4, 5)
















    




