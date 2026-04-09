# a porra da ia que deu a resposta
valores_brutos = [
    "R$ 1.500,00",          # Padrão Brasileiro
    "2500.50",              # Padrão Americano/Sistema
    "R$ 0,00",              # Valor Zero
    "VALOR NÃO INFORMADO",  # Texto (O "Vilão" que causa erro)
    "  R$ 10.000,50  ",     # Espaços sobrando
    "500",                  # Inteiro em string
    "Sem valor",            # Outro texto inesperado
    "R$ 1.200,80"           # Padrão Brasileiro
]

valores_finais_numericos = []

for valor in valores_brutos:
    try:
        # 1. Faça a limpeza que você criou (strip e replaces)
        item_tratado = valor.strip().replace("R$", "").replace(".", "").replace(",", ".")
        
        # 2. Converta para número de verdade
        numero = float(item_tratado)
        
        # 3. Adicione na lista de números
        valores_finais_numericos.append(numero)
        
    except ValueError:
        # O que o Python deve fazer quando encontrar "Sem valor"?
        # Imprima uma mensagem avisando qual item deu erro
        print(f"Pulei o item '{valor}' pois não é um número válido.")
        # O loop continuará automaticamente para o próximo item

print("Lista final de números:", valores_finais_numericos)