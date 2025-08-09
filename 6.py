"""
6. Faça um programa que imprima na tela os números de 1 a 20, um abaixo do outro. 
   Depois modifique o programa para que ele mostre os números um ao lado do outro.
"""
#Math.ceil(f) = arredonda para cima
#Math.floor(f) = arredonda para baixo



#Outras formas de executar
"""
n = 1
while n <= 20:
print(n)
print(n, end = ' - ')
n += 1

---
for i in range(20):
ptint(i+1)

"""

print('Mostrando números de 1 a 10 de forma crescente')

for numero1 in range(1,20):

 print(numero1)
 print('------------')

print('-')
print('-')
print('-')
for numero2 in range(20,0,-1):
 
 print(numero2)
 print('------------')

