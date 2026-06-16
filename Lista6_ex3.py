'''
3. Uma escola deseja saber se existem alunos cursando, simultaneamente, as disciplinas
Lógica e Linguagem de Programação. Coloque os números das matrículas dos alunos
que cursam Lógica em uma lista, no máximo 10 alunos. Coloque os números das
matrículas dos alunos que cursam Linguagem de Programação em outra lista, no
máximo 8 alunos. Mostre o número de matrícula que aparece nas duas listas.

'''

logica = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
linguagem = [1, 2, 3, 4, 5, 6, 7]
cursam_as_2 = []

for item_logica in logica:

    for item_linguagem in linguagem:
        if item_linguagem == item_logica:
            cursam_as_2.append(item_logica)

print(f"logica: {logica}")
print(f"Linguagem: {linguagem}")
print(f"Cursam as duas: {cursam_as_2}")