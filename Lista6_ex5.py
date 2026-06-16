'''
5. Dado as listas A e B de tamanho 6 e do tipo float faça um programa em C que,
utilizando um laço de repetição, e, utilizando outro laço, inicialize os valores de ambas
as listas, some os valores posição por posição e guarde o novo valor na lista A.
'''

a = []
b = []

for i in range(6):
    valor_a = float(input(f"Adicione o {i}º  valor a lista A: "))
    valor_b = float(input(f"Adicione o {i}º valor a lista B: "))
    a.append(valor_a)
    b.append(valor_b)

for item_a in a:

    for item_b in b:
        soma = item_a + item_b
        a.append()



print(a)
