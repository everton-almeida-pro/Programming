'''
(PT-BR) 15. Faça um algoritmo que recebe um valor e mostre se o mesmo é par ou impar.

(ENG) 15. Write an algorithm that takes a number as input and determines whether it is even or odd.
'''

value = int(input("Enter a value"))

if (value % 2 == 0):
    print(f"Even Number: {value}")
    print("Even Number:", format(value))
else:
    print(f"Odd Number: {value}")
    print("Odd Number:", format(value))