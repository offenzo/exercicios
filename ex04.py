from datetime import datetime
from calendar import monthrange

dados = [
"10/01/2026", 
"2026-03-15",
"DATA NÃO CONSTA",
"05/12/26",
"Pendente"
]

datasFinais = []

for data in dados:
    try:
        dataTradada = data.strip().replace("-", "/").replace("2026", "26").replace("26", "2026")
        numero = [int(x) for x in dataTradada.split("/")]
        if len(numero) == 3:
            datasFinais.append(numero)
    except ValueError:
        print(f"Pulei o item '{data}' pois não é uma data válida.")

    datasFormatadas = []
    for dia, mes, ano in datasFinais:
        try:
            data_obj = datetime(ano, mes, dia)
            datasFormatadas.append(data_obj.strftime("%d/%m/%Y"))
        except ValueError:
            #corrigir datas inválidas
            if mes < 1 or mes > 12:
                mes = max(1, min(12, mes))  #limita entre 1 e 12

            max_dia = monthrange(ano, mes)[1]  #pega o último dia do mês
            dia = min(dia, max_dia)  #se dia > último dia do mês, corrige
            data_obj = datetime(ano, mes, dia)
            datasFormatadas.append(data_obj.strftime("%d/%m/%Y"))

print("Datas formatadas:", datasFormatadas)