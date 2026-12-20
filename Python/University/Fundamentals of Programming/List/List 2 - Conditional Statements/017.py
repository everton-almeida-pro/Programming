"""
(PT-BR) 17. Faça um algoritmo que leia dois números e identifique se são iguais ou diferentes.
Caso eles sejam iguais, mostre uma mensagem dizendo que ees são iguais. Caso sejam diferentes,
informe qual número é o maior, e uma mensagem que são diferentes.

(ENG) 17. Write an algorithm that reads two numbers and determines whether they are equal or different.
If they are equal, display a message stating that they are equal. If they are different,
report which number is larger, and display a message stating that they are different.
"""

number_one = int(input("Enter a number one: "))
number_two = int(input("Enter a number two: "))

if (number_one == number_two):
    print(f"Equal: {number_one} = {number_two}")
    print("Equal: {} = {}".format(number_one, number_two))
else:
    print(f"Different: {number_one} ≠ {number_two}")
    print("Different: {} ≠ {}".format(number_one, number_two))