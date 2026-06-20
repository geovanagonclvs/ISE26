from datetime import datetime

def converter_e_validar_data(data_agora):

    objeto_datatime = datetime.now()
    
    print(f"\nA data de hoje no formato do brasil é: {data_agora}  ")

    print("\nConvertendo para o formato YYYY/MM/DD...\n")
    
    data_padrao = objeto_datatime.strftime("%Y/%m/%d")

    print(data_padrao)

converter_e_validar_data("18/06/2026")

