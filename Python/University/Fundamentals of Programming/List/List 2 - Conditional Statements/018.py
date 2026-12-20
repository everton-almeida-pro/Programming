"""
(PT-BR) 18. As maçãs custam R$ 0.30 cada. e forem compradas pelo menos do que uma dúzia, e
R$ 0.25 se forem comprados pelo menos doze. Escreva um algoritmo que leia o número de maças
compradas, calcule  emostre o valor todal da compra.

(ENG) 18. Apples cost R$ 0.30 each if fewer than a dozen are purchased, and
R$ 0.25 each if at least twelve are purchased. Write an algorithm that reads the number of apples
purchased, calculates, and displays the total cost of the purchase.
"""

number_of_apples = int(input("Enter a positive number of apples: "))

if (number_of_apples < 12):
    value = 0.30 * number_of_apples
    print(f"Total value: {value}")
    print("Total value: {}".format(value))
else:
    value = 0.25 * number_of_apples
    print(f"Total value: {value}")
    print("Total value: {}".format(value))