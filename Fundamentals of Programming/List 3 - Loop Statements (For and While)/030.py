'''
(PT-BR) Questão 30. Escreva um algoritmo que leia a idade de 10 pessoas, calcule e mostre a quantidade
de pessoas maiores de idade.

(ENG) Question 30. Write an algorithm that reads the ages of 10 people, calculates, and displays the number
of people who are of legal age.
'''

greater_quantity = 0

for i in range(1, 11):
    age = int(input("Enter the person's age: "))

    if (age >= 18):
        greater_quantity += 1

print(f"\nExistem {greater_quantity} pessoas maiores de idade")
print(f"Existem {10 - greater_quantity} pessoas menores de idade\n")
