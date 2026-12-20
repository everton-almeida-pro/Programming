'''
(PT-BR) Questão 28. Fazer um algoritmo que calcule e mostre a soma dos cem primeiros números inteiros.

(ENG) Question 28. Write an algorithm that calculates and displays the sum of the first 100 integers.
'''

sum_of_one_hundred = 0

for i in range(1, 101):
    sum_of_one_hundred += i

print(f"SUM OF THE FIRST 100 INTEGER NUMBERS: {sum_of_one_hundred}\n")