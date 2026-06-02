# Python pode manipular texto
# Representa texto pelo tipo str (string)
# Inclui caracteres, palavras, nomes, frases
# Podem ser colocados entre aspas simples ou duplas com o mesmo resultado

print('A')
print('Bola')
print('Rogerio')
print('Um dia eu vi uma estrela cadente')

print('d\'agua') # para colocar aspas dentro das aspas precisa escapá-la com ( \ )

# ou

print("d'agua") # utilizar aspas duplas

print("Ola, Jorge\nMeu grande amigo") # \n significa nova linha

# o que o print faz?

s = "Lembrei daquela sexta feira\nPé descalso e poeira \"trecho de musica\""
print(s)
print(r'C:\this\name')

# strings podem ser concatenadas
print(2 * "ro" + "noa") # roronoa

# strings podem ser indexadas
palavra = "Rogerio"
print(palavra[0])
print(palavra[2])
print(palavra[4])

# strings são imutaveis
# palavra[0] = "J"
# resulta em erro

# len() retorna tamanho da string
print(len(palavra))
