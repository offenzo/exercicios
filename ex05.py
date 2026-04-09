#**Objetivo:** Extrair apenas os dígitos numéricos.

processos_brutos = ["0001234-56.2026.8.26.0001", "123456 2026", "0009876/54"]

processos_limpos = []

for processo in processos_brutos:
    numeros = ''.join(filter(str.isdigit, processo))
    processos_limpos.append(numeros)

print("Processos limpos:", processos_limpos)