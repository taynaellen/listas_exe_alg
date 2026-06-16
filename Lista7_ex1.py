'''
1 - Crie duas listas vazias: nomes e medias. Escreva um programa que peça ao usuário
para digitar o nome de 5 alunos e a média final de cada um. Guarde os nomes na
primeira lista e as médias na segunda lista.
Cálculos exigidos: Após o cadastro, o programa deve percorrer as listas e calcular a
média geral da turma.
Saída: Imprima o nome de cada aluno ao lado de sua nota e, ao final, informe quantos
alunos ficaram acima da média geral da turma.

'''
nomes = []
medias = []

for i in range(5):
    nome = str(input("Digite o nome do aluno: "))
    media = float(input(f"Digite o a média do aluno {nome}: "))

    nomes.append(nome)
    medias.append(media)

# media_geral = sum(medias) / len(medias)
soma_medias = 0
for i in medias:
    soma_medias += i

media_geral = soma_medias / len(medias)

indice = 0
for item in nomes:
    print(f"Aluno: {item}")
    indice += 1
for item in medias:
    print(f"Média: {item}")


print(f"A media geral foi de {media_geral}")

