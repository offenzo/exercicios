dadosSujos = ["Google Brasil LTDA", "google brasil", "GOOGLE BRASIL ", "Google Brasil s.a.", "Google Brasil - BR"]
dadosLimpos = []

for item in dadosSujos:

    if "Brasil" in item:
        itemLimpo = item.upper().strip().replace("-", "").replace("S.A.", "").replace("LTDA", "").replace(" BR ", "")
    
    if "GOOGLE" in itemLimpo:
        itemLimpo = "GOOGLE BRASIL"
        
    dadosLimpos.append(itemLimpo)

print(dadosLimpos)