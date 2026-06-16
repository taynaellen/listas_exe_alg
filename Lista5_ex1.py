"""
1. Crie um programa que exiba um menu interativo para o usuário com
opções de conversão de medidas.
O programa deve rodar continuamente até que o usuário escolha a
opção de sair.
O menu deve ter 3 opções: Converter Celsius para Fahrenheit,
Converter Metros para Centímetros e Sair.
Crie uma função específica para cada cálculo de conversão.
Se o usuário digitar uma opção que não existe, o programa deve
avisar que a opção é inválida e mostrar o menu novamente.
"""

while True:
    operacao = str(input("Selecione a operação: \n [x] Converter Celsius para Fahrenheit \n [y] Converter Metros para Centímetros \n [s] Sair: "))

    def celsius_para_fahrenheit(n):
            f = (n * 1.8) + 32
            return f

    def metros_para_cm(n):
            cm = n * 100
            return cm

    if operacao == "s":
        break
    else:
        
        if operacao == "x":
            valor = float(input("Digite o valor em celsius para converter em fahrenheit: "))
            resultado = celsius_para_fahrenheit(valor)
            print(resultado)

        elif operacao == "y":
            valor = int(input("Digite o valor em metros para converter em cm: "))
            resultado = metros_para_cm(valor)
            print(resultado)