'''
4. Dado uma lista A de tamanho 8 e do tipo inteiro faça um programa em Python que,
utilizando um laço de repetição, receba os valores de entrada e, utilizando outro laço
de repetição, verifique qual o maior valor da lista e apresente esse valor.

'''

lista = []

for i in range(8):
    valor = int(input("Adicione um valor a lista: "))
    lista.append(valor)

# maior_valor = max(lista)
maior_valor = lista[0]
for i in lista:
    if i > maior_valor:
        maior_valor = i

print(f"O maior valor da lista é: {maior_valor}")