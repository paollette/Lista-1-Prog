# FUNCIONANDO
# Soma, multi, impar ou par

# Título para o usuário
print("Soma, Multiplicação, Ímpar ou Par")
print("")

# Recebe os inputs do usuário
n1 = int(input("Digite o primeiro número: "))
n2 = int(input("Digite o segundo número: "))
n3 = int(input("Digite o terceiro número: "))

# Verifica se ele preenche os requisitos para ser classificado "soma" e, em seguida, imprime "soma"
if (n1+n2) == n3 or (n2+n3) == n1 or (n1+n3) == n2:
    print("soma")

# Verifica se preenche os requisitos para ser classificado "multi" e, em seguida,imprime "multi"
elif (n1*n2) == n3 or (n2*n3) == n1 or (n1*n3) == n2:
    print("multi")

# Se não preencher nenhum dos requisitos anteriores, faz uma segunda verificação de ímpar ou par
else:
    # Realiza a soma para a verificação
    soma = n1+n2+n3

    # Verifica se é par e imprime
    if soma % 2 == 0:
        print("par")
    
    # Verifica se é ímpar e imprime
    else:
        print("ímpar")
