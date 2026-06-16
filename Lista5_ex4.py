"""
Faça uma função que recebe um valor inteiro e verifica se o valor é
par ou ímpar. A função deve retornar um valor inteiro. 
"""
def verificar_par(n):
    if n % 2 == 0:
        print("é par")
        return 1
    else:
        print("é impar")
        return 0
    
teste = verificar_par(1)
print(teste)