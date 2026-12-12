'''
(PT-BR) Questão 40. Escreva um algoritmo que leia os valores de K e N. Calcule e mostre o valor de K^N.

(ENG) Question 40. Write an algorithm that reads the values of K and N. Calculate and display the value of K^N.
'''

K = int(input("Enter the value of K: "))
N = int(input("Enter the value of N: "))

result = 1
for i in range(N):
    result *= K

print(f"{K}^{N} = {result}")   