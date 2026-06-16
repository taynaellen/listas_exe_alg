'''
2. Faça um programa que carregue uma lista com oito números inteiros e mostre:
a. Os números múltiplos de dois;
b. Os números múltiplos de três;

'''

lista = [1, 2, 3, 4, 5, 6, 7, 8]
multiplos_2 = []
multiplos_3 = []

for i in lista:
    if i % 2 == 0:
        multiplos_2.append(i)
    if i % 3 == 0:
        multiplos_3.append(i)

print(f"os multiplos de 2 são: {multiplos_2}")
print(f"os multiplos de 3 são: {multiplos_3}")