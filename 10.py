
"""
10. Faça um programa que receba dois números inteiros e gere os 
números inteiros que estão no intervalo compreendido por eles.
"""

n1 = int(input('Digite o primeiro n°: '))
n2 = int(input('Digite o segundo n°: '))

for i in range(n1, n2+1): #(n1+1, n2) intervalo entre eles = sem eles

    print(i, end=" ")
    #Print(i)
