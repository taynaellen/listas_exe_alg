"""
Dado um inteiro positivo n, determinar o fatorial de n, que denotamos por n!.

5! = 5 * 4 * 3 * 2 * 1
"""

n = int(input("Digite um numero inteiro positivo: "))

multiplicacao = 1

for i in range(1, n + 1):
    multiplicacao *= i

print(f"O fatorial de {n} é {multiplicacao}")