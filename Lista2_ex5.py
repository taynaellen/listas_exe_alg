contagem = 0
lista = []

for numeros in range(5):
    numero = int(input("Digite um numero: "))
    if numero > 100:
        contagem += 1
        lista.append(numero)

print(f"Foram digitados {contagem} numero maiores que 100")
print(f"Lista: {lista}")