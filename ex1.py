"""
Faça um programa que leia uma lista de 10 números e os mostre em ordem inversa
"""

qtnumero = int(input('Digite a quantidade de números: '))
lista = []

for i in range(qtnumero):
    numero = int(input(f'Digite o {i+1}º número: '))
    #Insert e append para adicionar na lista
    lista.append(f'{numero}')

print(lista)