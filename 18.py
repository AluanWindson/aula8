"""
18. Faça um programa que, dado um conjunto de N números, determine o menor valor,
o maior valor e a soma dos valores.
"""

#qtnumero = int(input('Digite a quantidade de números: '))
lista = []

for i in range(4):
    numero = int(input(f'Digite o {i+1}º número: '))
    #Insert e append para adicionar na lista
    lista.append(numero)
print('---------')
print('Ordem de entrada', lista)
print('---------')
lista.reverse()
print('Ordem inversa', lista)
print('---------')
print(f'Valor máximo: {max(lista)}')
print('---------')
print(f'Valor mínimo: {min(lista)}')
print('---------')
print(f'Ordenação: {sorted(lista)}')
lista.reverse
print('---------')
print(lista.reverse)