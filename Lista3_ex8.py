"""
Dados n e uma sequência de n números inteiros positivos, determinar a soma dos
números pares, dos ímpares e as respectivas quantidades de cada um dos
subconjuntos.
""" 
impares = []
pares = []

n = int(input("Digite o valor da sequência: "))

for i in range(n):
    numero = int(input("Digite um número: "))

    if numero % 2 == 0:
        pares.append(numero)
    else:
        impares.append(numero)

soma_pares = sum(pares)
print(f"A soma dos pares é igual a: {soma_pares}, e a quantidade: {len(pares)}")

soma_impares = sum(impares)
print(f"A soma dos impares é igual a: {soma_impares}, e a quantidade: {len(impares)}")
