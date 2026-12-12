'''
(PT-BR) Questão 41. Escreva um programa que calcule as n primeiras potências do número k.
Para n = 3 e k = 2 teremos:

• 2 elevado a 1 = 2
• 2 elevado a 2 = 4
• 2 elevado a 3 = 8

(ENG) Question 41. Write a program that calculates the first n powers of the number k.
For n = 3 and k = 2, we have:

• 2 to the power of 1 = 2
• 2 to the power of 2 = 4
• 2 to the power of 3 = 8
'''

n = int(input("Enter the number n: "))
K = int(input("Enter the number K: "))

for i in range(1, n + 1):
    print(f"• {K} to the power of {i} = {K**i}")