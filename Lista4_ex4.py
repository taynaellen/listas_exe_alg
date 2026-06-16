"""
Faça um procedimento que recebe por parâmetro os valores necessários para o
cálculo da fórmula de báskara e imprima as suas raízes, caso seja possível calcular

Baskara -> (-b±√(b²-4ac))/(2a)

ax2+bx+c=0

Δ < 0 → não tem raiz real
Δ = 0 → tem 1 raiz
Δ > 0 → tem 2 raízes

"""

def calcular_raizes(a, b, c):
    delta = ((b ** 2) - 4 * a * c)

    if delta < 0:
        print("Delta é menor que 0, não há raiz real")
    
    else:
        x1 = (-b + delta ** 0.5) / (2 * a)
        x2 = (-b - delta ** 0.5) / (2 * a)

        print(f"Delta = {delta}, X1 = {x1}, X2 = {x2}")

calcular_raizes(1, -5, 6)
