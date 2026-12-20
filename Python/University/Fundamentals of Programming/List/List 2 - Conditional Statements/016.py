"""
(PT-BR) 16. Faça um algoritmo que recebe um valor inteiro, caso esse número seja positivo,
mostre o valor digitado, caso seja negativo mostre o valor digitado com o sinal invertido.

(ENG) 16. Write an algorithm that takes an integer as input. If the number is positive,
display the entered value; if it is negative, display the entered value with the sign reversed.
"""

integer_value = int(input("Enter a integer value: "))

if (integer_value >= 0):
    positive = integer_value
    print(f"Positive: {integer_value}")
    print("Positive:", format(positive))
else:
    negative = integer_value
    print(f"Negative: {integer_value}")
    print("Negative:", format(negative))