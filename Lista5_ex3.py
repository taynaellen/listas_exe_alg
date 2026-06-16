"""
Faça uma função que recebe um valor inteiro e verifica se o valor é
positivo ou negativo. A função deve retornar um valor inteiro.
"""
def verificar(n):
    if n < 0:
        print(f" {n} é um valor negativo")
        return 0
    elif n == 0:
        print("O valor é 0")
        return 0
    else:
        print(f"{n} é um valor positivo")
        return 1
    
teste = verificar(0)
print(teste)