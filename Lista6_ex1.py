'''
1. Faça um programa que carregue uma lista de seis elementos numéricos inteiros e
mostre:
a. A quantidade de números pares;
b. Quais são os números pares;
c. A quantidade de números ímpares;
d. Quais são os números ímpares.

'''

lista = [1, 2, 3, 4, 5, 6]
pares = []
impares = []

for i in lista:
    if i % 2 == 0:
        pares.append(i)
    else:
        impares.append(i)

print(f"A lista contém {len(pares)} numeros pares. Que são: {pares}")
print(f"A lista contém {len(impares)} numeros impares. Que são: {impares}")