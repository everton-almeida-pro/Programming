'''
(PT-BR) 3. Fazer um algoritmo que obtenha dois números inteiros, x e y, mostre o quociente e
o resto da divisão inteira entre eles.

(ENG) 3. Write an algorithm that takes two integers, x and y, and returns the quotient and
remainder of the integer division between them.
'''

x = int(input("Enter an integer x: "))
y = int(input("Enter an integer y: "))

quotient = x / y
remainder = x % y

print(f"\nQuotient: {quotient}\nRemainder: {remainder}")

print("\nQuotient: ", quotient)
print("Remainder: ", remainder)

print("\n{} and {}".format(quotient, remainder))