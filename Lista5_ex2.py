"""
Desenvolva um programa que simule as operações básicas de um
caixa eletrônico. O cliente começa com um saldo de R$ 0,00. O
programa deve exibir um menu contínuo com as seguintes regras:
• O menu deve ter 4 opções: Ver Saldo, Depositar, Sacar e Sair.
• Crie uma função para o depósito e outra para o saque. Ambas
devem receber o saldo atual e o valor da operação. Obs:
devem retornar o saldo atualizado.
• A função de saque não pode permitir que o usuário saque um
valor maior do que ele tem na conta (deve exibir uma
mensagem de erro).
• Valores de depósito e saque não podem ser negativos
"""
def deposito(saldo, deposito):
    if deposito < 0:
        print("Deposite um valor válido")
    else:
        saldo += deposito
        print(f"R${deposito} depositado com sucesso!")
        return saldo

def saque(saldo, saque):
    if saque > saldo:
        print("Saldo insuficiente")
    else:
        saldo -= saque
        print(f"R${saque} sacado com sucesso!")
        return saldo

saldo_atual = 0

while True:
    operacao = str(input("Selecione a operação desejada: \n [v] Ver Saldo \n [d] Depositar \n [s] Sacar \n [sair] Sair \n Opção: "))


    if operacao == "sair":
        print("Finalizando programa")
        break

    elif operacao == "v":
        print(saldo_atual)

    elif operacao == "d":
        valor_deposito = float(input("Qual valor quer depositar?:  "))
        saldo_atual = deposito(saldo_atual, valor_deposito)

    elif operacao == "s":
        valor_saque = float(input("Qual valor deseja sacar?: "))
        saldo_atual = saque(saldo_atual, valor_saque)