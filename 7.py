#7. Faça um programa que leia 5 números e informe o maior número.

#usar desta forma para situações em que não estivermos apresentando parâmentro

maior = float('-inf')
menor = float('inf')

for i in range(5):
 n = int (input(f'Informe um {i+1}º número: '))

 if maior < n:
    maior = n

 if menor > n:
    menor = n 

print(f'O maior número digitado foi: {maior}')
print(f'O menor número digitado foi: {menor}')
    