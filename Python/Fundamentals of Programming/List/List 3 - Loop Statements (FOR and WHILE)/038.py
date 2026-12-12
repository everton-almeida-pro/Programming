'''
(PT-BR) Questão 38. Faça um algoritmo que leia um valor x, calcule e mostre os 20 primeiros termos
da série:

S = 1/(x − 1) + 1/(x − 2) + 1/(x − 3) + ...

(ENG) Question 38. Write an algorithm that reads a value x, calculates, and displays the first 20 terms
of the series:

S = 1/(x − 1) + 1/(x − 2) + 1/(x − 3) + ...
'''

x = int(input("Enter a value for x: "))

if (x <= 20):
    print("x must be greater than 20.")
else:
    S = 0
    for i in range(1, 21):
        S += 1 / (x - i)
    print(f"S = {S}")   