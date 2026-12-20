"""
(PT-BR) 19. Escreva um agloritmo que receba três valores inteiros e mostre o valor do maior
número digitado pelo usuário.

(PT-BR) 19. Write an algorithm that takes three integers as input and displays the value of the largest
number entered by the user.
"""

integer_value_one = int(input("Enter a integer value one: "))
integer_value_two = int(input("Enter a integer value two: "))
integer_value_three = int(input("Enter a integer value three: "))

if (integer_value_one > integer_value_two > integer_value_three):

    print(f"the largest number entered by the user: {integer_value_one}")
    print("the largest number entered by the user: {}".format(integer_value_one))

elif (integer_value_one > integer_value_three > integer_value_two):

    print(f"the largest number entered by the user: {integer_value_one}")
    print("the largest number entered by the user: {}".format(integer_value_one))

elif (integer_value_two > integer_value_one > integer_value_three):

    print(f"the largest number entered by the user: {integer_value_two}")
    print("the largest number entered by the user: {}".format(integer_value_two))

elif (integer_value_two > integer_value_three > integer_value_one):

    print(f"the largest number entered by the user: {integer_value_two}")
    print("the largest number entered by the user: {}".format(integer_value_two))

elif (integer_value_three > integer_value_one > integer_value_two):

    print(f"the largest number entered by the user: {integer_value_three}")
    print("the largest number entered by the user: {}".format(integer_value_three))

else:

    print(f"the largest number entered by the user: {integer_value_three}")
    print("the largest number entered by the user: {}".format(integer_value_three))