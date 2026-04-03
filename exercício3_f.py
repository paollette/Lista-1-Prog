# FUNCIONANDO
# Verificação de Triângulos

# Título da aplicação para o usuário
print("Verificação de Triângulos")
print("")

# Recebendo os inputs do usuário
lado1 = int(input("Digite o tamanho do primeiro lado: "))
lado2 = int(input("Digite o tamanho do segundo lado: "))
lado3 = int(input("Digite o tamanho do terceiro lado: "))

# Definindo uma variável que vai verificar se estamos lidando com um triângulo ou não
triangulo = False

# Verificação do triângulo, se estiver dentro da conformidade vai retornar que triangulo = True, ou seja, os lados formam um triângulo
if (lado2 - lado3) < lado1 and lado1 < (lado2 + lado3):
    if (lado1 - lado3) < lado2 and lado2 < (lado1 + lado3):
        if (lado1 - lado2) < lado3 and lado3 < (lado1 + lado2):
            triangulo = True

# Imprimindo de uma vez se estivermos lidando com números que não formam um triângulo
if triangulo is False:
    print("")
    print("Os lados não formam um triângulo :(")

# Verificando e imprimindo caso estejamos trabalhando com um triângulo
else:

    # Vericação de o triângulo possui todos os lados iguais
    if lado1 == lado2 and lado2 == lado3:
        print("")
        print("Ele é um triângulo Equilátero!")

    # Verificação se o triângulo possui dois lados iguais
    elif (lado1 == lado2 and lado1 != lado3) or (lado2 == lado3 and lado2 != lado1) or (lado1 == lado3 and lado3 != lado2):
        print("")
        print("É um triângulo Isósceles!")
    
    # Verificação se o triângulo não possui nenhum lado igual 
    elif lado1 != lado2 and lado2 != lado3 and lado1 != lado3:
        print("")
        print("É um triângulo Escaleno!")


