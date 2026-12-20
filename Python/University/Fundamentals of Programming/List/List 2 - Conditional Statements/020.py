"""
(PT-BR) 20. Escrever um algoritmo que leia três valores inteiros dstintos e os escreva em ordem
crescente.

(PT-BR) 20. Write an algorithm that reads three distinct integer values and prints them in
ascending order.
"""

integer_value_one = int(input("Enter a integer value one: "))
integer_value_two = int(input("Enter a integer value two: "))
integer_value_three = int(input("Enter a integer value three: "))

if ( (integer_value_one > integer_value_two > integer_value_three) and
    (integer_value_one != integer_value_two != integer_value_three) ):

    print(f"the largest number entered by the user: {integer_value_one}")
    print("the largest number entered by the user: {}".format(integer_value_one))

elif ( (integer_value_one > integer_value_three > integer_value_two) and
      (integer_value_one != integer_value_three != integer_value_two) ):

    print(f"the largest number entered by the user: {integer_value_one}")
    print("the largest number entered by the user: {}".format(integer_value_one))

elif ( (integer_value_two > integer_value_one > integer_value_three) and
      (integer_value_two != integer_value_one != integer_value_three) ):

    print(f"the largest number entered by the user: {integer_value_two}")
    print("the largest number entered by the user: {}".format(integer_value_two))

elif ( (integer_value_two > integer_value_three > integer_value_one) and
      (integer_value_one != integer_value_two != integer_value_three) ):

    print(f"the largest number entered by the user: {integer_value_two}")
    print("the largest number entered by the user: {}".format(integer_value_two))

elif ( (integer_value_three > integer_value_one > integer_value_two) and
      (integer_value_three != integer_value_one != integer_value_two) ):

    print(f"the largest number entered by the user: {integer_value_three}")
    print("the largest number entered by the user: {}".format(integer_value_three))

elif ( (integer_value_three > integer_value_two > integer_value_one) and
      (integer_value_three != integer_value_two != integer_value_one) ):

    print(f"the largest number entered by the user: {integer_value_three}")
    print("the largest number entered by the user: {}".format(integer_value_three))

else:

    print(f"Are not distinct.")
    print("Are not distinct.")