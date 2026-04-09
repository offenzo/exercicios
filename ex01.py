tribunaisSujos = ["TJSP", "tjsp", "Tribunal da Justiça de São Paulo", "TJSP-"]
tribunaisLimpos = []

for item in tribunaisSujos:
    
    #Padronização
    if "SP" in item:
        ItemLimpo = item.upper().strip().replace("-", "")

    #Tradução
    if "TRIBUNAL DA JUSTIÇA " in ItemLimpo:
        ItemLimpo = "TJSP"

    tribunaisLimpos.append(ItemLimpo)

print(tribunaisLimpos)