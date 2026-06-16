'''
2 - Um pequeno comércio quer analisar as movimentações do dia. Crie um programa
que receba várias entradas financeiras e armazene-as em uma única lista chamada
movimentações.
Valores positivos representam vendas (receitas) e valores negativos representam
pagamentos (despesas). Pare de registrar quando o usuário digitar 0.
Cálculos exigidos: Percorra a lista para calcular o total arrecadado (soma dos
positivos), o total gasto (soma dos negativos) e o saldo final do dia (receitas +
despesas).
Saída: Imprima um relatório financeiro simples mostrando esses três valores. Mostre
também uma mensagem de "Lucro" se o saldo for positivo, ou "Prejuízo" se for
negativo.
'''

movimentacoes = []
receitas = []
despesas = []

while True:
    valor = float(input("Qual valor foi movimentado? "))

    if valor < 0:
        despesas.append(valor)
    elif valor == 0:
        break
    elif valor > 0:
        receitas.append(valor)

soma_receitas = 0
for item in receitas:
    soma_receitas += item

soma_despesas = 0
for item in despesas:
    soma_despesas += item

saldo_final = soma_receitas + soma_despesas

print(f"O total de receitas foram: {soma_receitas}")
print(f"O total de despesas foram: {soma_despesas}")
print(f"O saldo final é de: {saldo_final}")

if saldo_final > 0:
    print(f"Houve um lucro de {saldo_final}")
if saldo_final < 0:
    print(f'Houve um prejuízo de: {saldo_final}')