'''
(PT-BR) Questão 35. Construa um algoritmo que calcule e mostre o valor de H, sendo H calculado por:

H = 1 + 2 + 3 + 4 + ... + N

(ENG) Question 35. Write an algorithm that calculates and displays the value of H, where H is calculated as follows:

H = 1 + 2 + 3 + 4 + ... + N
'''

N = int(input("Enter a value N: "))
H = 0

for i in range(1, N + 1):
    H += i

print(f"Value of H: {H}\n")
