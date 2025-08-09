"""
11. Altere o programa anterior para mostrar no final a soma dos números.
"""

soma = 0

n1 = int(input('Digite o primeiro n°: '))
n2 = int(input('Digite o segundo n°: '))

for i in range(n1, n2+1): #(n1+1, n2) intervalo entre eles = sem eles

    print(i, end=" ")
    #Print(i)

soma += i

print (f'A soma dos números é: {soma}')
      