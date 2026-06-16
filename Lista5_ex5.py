"""
Faça uma função que receba 3 valores inteiros por parâmetro e
imprima-os ordenados em ordem crescente. 
"""
def ordenar(a, b, c):
    lista = [a, b, c]
    lista.sort()
    print(lista)

ordenar(1, 3, 5)