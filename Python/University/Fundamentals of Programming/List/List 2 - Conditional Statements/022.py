"""
(PT-BR) 22. Escreva um algoritmo para ler 2 valores inteiros e uma das seguintes operações a
serem executadas: 1. Adição, 2. Subtração, 3. Divisão e 4. Multiplicação. Calcular e mostra o
resultado da operação.

(ENG) 22. Write an algorithm to read two integer values and one of the following operations to
be performed: 1. Addition, 2. Subtraction, 3. Division, and 4. Multiplication. Calculate and display the
result of the operation.
"""

integer_value_one = int(input("Enter a integer value one: "))
integer_value_two = int(input("Enter a integer value two: "))

operation = int(input("Enter the operation (1-4): "))

if (operation == 1):

    result = integer_value_one + integer_value_two
    print(f"the result of the operation is: {result}")
    print("the result of the operation is: {}".format(result))

elif (operation == 2):

    result = integer_value_one - integer_value_two
    print(f"the result of the operation is: {result}")
    print("the result of the operation is: {}".format(result))

elif (operation == 3):

    result = integer_value_one / integer_value_two
    print(f"the result of the operation is: {result}")
    print("the result of the operation is: {}".format(result))

elif (operation == 4):
    
    result = integer_value_one * integer_value_two
    print(f"the result of the operation is: {result}")
    print("the result of the operation is: {}".format(result))