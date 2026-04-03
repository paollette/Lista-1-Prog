# FUNCIONANDO
# Soma de números diferentes

# Título da aplicação para o usuário
print("Soma de números diferentes")
print("")

# Recebe os inputs do usuário
n1 = int(input("Digite o primeiro número: "))
n2 = int(input("Digite o segundo número: "))
n3 = int(input("Digite o terceiro número: "))

# Cria uma variável que vai armazenar o valor da soma, dependendo das condições
soma = 0

# Se o primeiro número não se repetir, recebe o número do primeiro, depois do segundo, e depois verifica o terceiro e o adiciona caso não
if n1 != n2 and n1 != n3:
    soma += n1
soma += n2
if n2 != n3:
    soma += n3

# Imprime os resultados para o usuário
print(f"Os números são {n1}, {n2} e {n3}")
print("O resultado é: ",soma)