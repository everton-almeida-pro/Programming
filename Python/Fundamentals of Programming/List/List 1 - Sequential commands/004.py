'''
(PT-BR) 4. Fazer um algoritmo que calcule e mostre:
a) A soma entre dois números
b) O produto entre eles
c) O quociente entre eles

(ENG) 4. Write an algorithm that calculates and displays:
a) The sum of two numbers
b) Their product
c) Their quotient
'''

num1 = float(input("Enter a number: "))
num2 = float(input("Enter another number: "))

sum = num1 + num2
product = num1 * num2
quotient = num1 / num2

print(f"\na) The sum of two numbers: {sum}\nb) The product: {product}\nc) The quotient: {quotient}")

print("\nThe sum of two numbers: ", sum)
print("The product of two numbers: ", product)
print("The quotient of two numbers: ", quotient)

print("\n{}, {} and {}".format(sum, product, quotient))