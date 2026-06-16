'''
4 - Crie um programa onde o usuário vai digitando os preços dos produtos que está
colocando no carrinho de supermercado. Armazene todos os preços em uma lista. O
cadastro termina quando o usuário digitar um valor negativo.
Cálculos exigidos: Calcule o valor total da compra. Se o cliente comprou mais de 10
itens no total, ele ganha um desconto fixo de 5% sobre o valor bruto.
Saída: Exiba a quantidade total de produtos comprados, o valor bruto, o valor do
desconto calculado e o valor final a ser pago
'''

precos = []

while True:
    preco = float(input(f"Digite o preco do produto: "))
    if preco <= 0:
        break
    precos.append(preco)

valor_total = 0
for i in precos:
    valor_total += i


valor_desconto = valor_total * 0.05

print(f"Foram comprados {len(precos)} produtos")
print(f"O Valor bruto foi de {valor_total}")
if len(precos) > 10:
    print(f"O Valor do desconto foi de {valor_desconto}")
    print(f"O Valor final é de {valor_total - valor_desconto}")

