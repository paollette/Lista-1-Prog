# FUNCIONANDO
# Contas em três entradas

# Título da aplicação para o usuário
print("Média, Soma, Produto, Maior e Menor valor de três números")
print("")

# Recebe os inputs do usuário
n1 = int(input("Digite o primeiro número: "))
n2 = int(input("Digite o segundo número: "))
n3 = int(input("Digite o terceiro número: "))

# Calcula a média soma e produto dos valores usando os operadores matemáticos
media = (n1 + n2 + n3)/3
soma = n1 + n2 + n3
produto = n1*n2*n3

# Verifica um por um qual valor é maior e armazena a informação na variável "maior_valor"
if n1 > n2 and n1 > n3:
    maior_valor = n1
elif n2 > n1 and n2 > n3:
    maior_valor = n2
else:
    maior_valor = n3

# Verifica um por um qual valor é menor e armazena a informação na variável "menor_valor"
if n1 < n2 and n1 < n3:
    menor_valor = n1
elif n2 < n1 and n2 < n3:
    menor_valor = n2
else:
    menor_valor = n3

# Imprime os resultados para o usuário
print(" Os resultado são:")
print("Média: ", media)
print("Soma: ", soma)
print("Produto: ", produto)
print("Maior número: ", maior_valor)
print("Menor número: ", menor_valor)