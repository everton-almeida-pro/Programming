'''
(PT-BR) Questão 32. Construa um algoritmo que leia um conjunto de 20 números inteiros e mostre qual
foi o maior valor fornecido.

(ENG) Question 32. Write an algorithm that reads a set of 20 integers and displays the
largest value in the set.
'''

highest_value_provided = int(input("Enter an integer: "))

for i in range(2, 21):
    integers_numbers = int(input("Enter a number to compare: "))

    if (highest_value_provided > integers_numbers):
        print(f"Maior valor fornecido: {highest_value_provided}")
    else:
        highest_value_provided = integers_numbers
        print(f"{integers_numbers}")

print(f"Maior valor fornecido: {highest_value_provided}")

