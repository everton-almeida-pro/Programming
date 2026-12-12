'''
(PT-BR) Questão 33. Calcular e mostrar a media aritmética dos números pares compreendidos entre 13 e 73.

(ENG) Question 33. Calculate and show the arithmetic mean of the even numbers between 13 and 73.
'''

sum = 0
quantity = 0

for i in range(14, 73, 2):
    sum += i

    if (i % 2 == 0):
        quantity += 1

arithmetic_mean = sum / quantity

print(f"Arithmetic Mean: {arithmetic_mean}")


