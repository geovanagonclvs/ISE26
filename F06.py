from datetime import datetime

def converter_e_validar_data(data_agora):
    
    print(f"\nA data de hoje no formato do brasil é: {data_agora}  ")

    print("\nConvertendo para o formato DD/MM/YYYYY...\n")
    
    data_padrao = datetime.strptime(data_agora,"%d/%m/%Y")

    print(data_padrao)

converter_e_validar_data("18/06/2026")

