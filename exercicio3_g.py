# FUNCIONANDO
# Moedas

# Título da aplicação para o usuário
print("Valor em Moedas")
print("")

# Recebe o input do usuario de qual valor em centavos vamos trabalhar
valor = int(input("Qual valor gostaria de verificar? (Digite a quantidade de centavos inteira. Ex: Digite 120 caso tenha R$1.20)"))

# Verifica quantas moedas vão ser necessárias, fazendo a conta do valor mais alto ao mais baixo para conseguir o menor numero de moedas necessário
# Verifica quantas moedas de 1 Real
moedas_1R = valor//100

# Retira o valor das moedas de 1 Real e refaz a conta para a próxima moeda (mesmo passo com as moedas de 25 e 1 centavo)
moedas_50c = (valor - (moedas_1R*100))//50
moedas_25c = (valor - (moedas_50c*50) - (moedas_1R*100))//25
moedas_1c = (valor - (moedas_25c*25) - (moedas_50c*50) - (moedas_1R*100))//1

# Imprime os resultados para o usuário
print("A quantidade de moedas foi: ")
print("")
print(f"{moedas_1R} moedas de 1 Real")
print(f"{moedas_50c} moedas de 50 centavos")
print(f"{moedas_25c} moedas de 25 centavos")
print(f"{moedas_1c} moedas de 1 centavo")
