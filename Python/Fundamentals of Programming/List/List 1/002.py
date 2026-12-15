'''
(PT-BR) 2. Fazer um algoritmo que leia um número e mostre o seu antecessor e sucessor.

(ENG) 2. Write an algorithm that reads a number and displays its predecessor and successor.
'''

number = int(input("Enter an integer: "))

predecessor = number - 1
sucessor = number + 1 

print(f"\nPredecessor: {predecessor}\nSucessor: {sucessor}")

print("\nPredecessor: ", predecessor)
print("Sucessor: ", sucessor)

print("\n{} and {}".format(predecessor, sucessor))
