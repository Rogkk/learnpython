# A sintaxe é usual, pode-se utilizar operadores matemáticos para realizar cálculos: `+`, `-`, `*`, `/` e `()`.

# Tipos de Variáveis:
# int → Número inteiro
# float → número com ponto flutuante (fracionario)

# Obs.: Uma divisão ( / ) sempre retorna float, para fazer uma divisão que retorne int deve-se utilizar ( // ). Para retornar o resto da divisão deve-se utilizar ( % ).

print(17/3)         # 5.666666666666667
print(17//3)        # 5
print(17%3)         # 2
print(5*3+2)        # quociente de piso * divisor + resto = 17

print()             # pula linha

# Para calcular potências utiliza-se ( ** )

print(5**2)      # 25
print(2**7)      # 128

print() 

# Sinal de igualdade ( = ) é utilizado para atribuir um valor para uma variável

largura = 20
altura = 5*9
print(largura*altura) # 20 * (5*9) = 900

print()
print()

# resumo

a = 10
b = 3

print(a + b)            # 13
print(a - b)            # 7
print(a * b)            # 30
print(a ** b)           # 1000
print(pow(a, b))        # 1000
print(a / b)            # 3.333333333
print(int(a / b))       # 3
print(a // b)           # 3
print(a % b)            # 1