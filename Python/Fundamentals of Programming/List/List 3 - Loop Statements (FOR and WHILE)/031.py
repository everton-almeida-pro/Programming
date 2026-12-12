'''
(PT-BR) Questão 31. A conversao de graus Fahrenheit para Celsius é obtida por:

C = (5/9) * (F − 32).

Faça um algoritmo que calcule e escreva uma tabela de graus Celsius em graus Fahrenheit, cujos graus
variem de 50 a 65 de 1 em 1.

(ENG) Question 31. The conversion from degrees Fahrenheit to degrees Celsius is given by:

C = (5/9) * (F − 32).

Write an algorithm that calculates and prints a table of degrees Celsius converted to degrees Fahrenheit, with values
ranging from 50 to 65 in increments of 1.
'''

print("CELSIUS - FAHRENHEIT: ")
for F in range(50, 66):
    C = (5/9) * (F - 32)

    print(f"\nCelsius: {C}")
    print(f"Fahrenheit: {F}")


