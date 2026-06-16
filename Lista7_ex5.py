'''
5 - Uma empresa fez uma pesquisa de satisfação onde as notas possíveis eram apenas 1
(Ruim), 2 (Bom) e 3 (Excelente). Crie uma lista longa simulando as respostas de 20
clientes (ex: votos = [1, 2, 3, 2, 2, 1, 3, ...]).
Cálculos exigidos: Crie uma lógica para contar quantas vezes cada nota aparece na
lista. Em seguida, calcule o percentual que cada categoria representa em relação ao total
de 20 votos.
Saída: Imprima um relatório gerencial informando a quantidade absoluta de votos e a
porcentagem para "Ruim", "Bom" e "Excelente". Indique também qual foi a avaliação
vencedora (a que teve mais votos).
'''
votos = [1, 2, 3, 2, 2, 1, 3, 2, 1, 3, 2, 1, 2, 3, 2, 3, 1, 3, 2, 3]

voto_1 = 0
voto_2 = 0
voto_3 = 0
for i in votos:
    if i == 1:
        voto_1 += 1
    elif i == 2:
        voto_2 += 1
    elif i == 3:
        voto_3 += 1

porcentagem_1 = voto_1 / len(votos) * 100
porcentagem_2 = voto_2 / len(votos) * 100
porcentagem_3 = voto_3 / len(votos) * 100


print(f"{porcentagem_1}% avaliaram como Ruim, {voto_1} votos")
print(f"{porcentagem_2}% avaliaram como Bom, {voto_2} votos")
print(f"{porcentagem_3}% avaliaram como Excelente, {voto_3} votos")

porcentagens = [porcentagem_1, porcentagem_2, porcentagem_3]
maior = max(porcentagens)
if maior == porcentagem_1:
    print("A avaliação vencedora foi Ruim")
elif maior == porcentagem_2:
    print("A avaliação vencedora foi Bom")
elif maior == porcentagem_3:
    print("A avaliação vencedora foi Excelente")