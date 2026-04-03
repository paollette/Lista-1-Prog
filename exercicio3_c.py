# FUNCIONANDO
# Loja de CD's

# Título da aplicação para o usuário
print("Loja de CD's")
print("")

# Expõe as opções que o usuário possui e armazena sua resposta
print("Bem vindos a loja, temos essas opções de CD's: Verde, Azul, Amarelo e Vermelho")
resp = input("Qual a cor do CD que gostaria de consultar? ")

# Variável que vai armazenar qual valor o CD vai ter
valor = 0

# Verificação da resposta do usuário e definição do valor de acordo com ela
if resp == "Verde":
    valor = 10
elif resp == "Azul":
    valor = 20
elif resp == "Amarelo":
    valor = 30
elif resp == "Vermelho":
    valor = 40

# Informa se a resposta não foi correspondente as opções
else:
    print("Houve um erro")

# Imprime o valor final ao usuário
print(f"O preço é R${valor}.00")