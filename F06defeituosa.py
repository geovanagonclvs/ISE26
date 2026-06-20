from datetime import datetime

def converter_e_validar_data_teste1(data_agora):
   
    print(f"\nA data de hoje no formato do brasil é: {data_agora}  ")

    print("\nConvertendo para o formato YYYY/MM/DD...\n")
    
    data_padrao = datetime.strptime(data_agora, "%d/%m/%Y")

    print(data_padrao.strftime("%d/%m/%Y"))


converter_e_validar_data_teste1("18/06/2026")

def converter_e_validar_data_teste2(data_agora):

    data = "20/06/2026"

    print(f"\nA data de hoje no formato do brasil é: {data_agora}  ")

    print("\nConvertendo para o formato YYYY/MM/DD...\n")
    
    data_padrao = datetime.strptime(data, "%d/%m/%Y")

    print(data)

converter_e_validar_data_teste2("18/06/2026")

def converter_e_validar_data_teste3(data_agora):

    print(f"\nA data de hoje no formato do brasil é: {data_agora}  ")

    print("\nConvertendo para o formato YYYY/MM/DD...\n")
    
    objeto_de_data = datetime.strptime(data_agora, "%d/%m/%Y")

    data_agora = objeto_de_data.replace(year=2025)

    print(data_agora)

converter_e_validar_data_teste3("18/06/2026")

def converter_e_validar_data_teste4(data_agora):

    print(f"\nA data de hoje no formato do brasil é: {data_agora}  ")

    print("\nConvertendo para o formato YYYY/MM/DD...\n")

    data = data_agora[6:10] + "/" + data_agora[3:5] + "/" +  data_agora[0:2]

    print(data)


converter_e_validar_data_teste4("18/06/2026")

    





    
   












    







