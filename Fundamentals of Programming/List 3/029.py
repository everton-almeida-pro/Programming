'''
(PT-BR) Questão 29. Fazer um algoritmo que leia 5 numeros e verifique se ele está entre 100 e 200.
Se estiver na faixa, mostrar ”Voce digitou um numero entre 100 e 200”, se não estiver na faixa,
mostrar ”Voce digitou um número fora da faixa entre 100 e 200”.

(ENG) Question 29. Write an algorithm that reads 5 numbers and checks whether each one is between 100 and 200.
If it is within the range, display “You entered a number between 100 and 200”; if it is not within the range,
display “You entered a number outside the range between 100 and 200.”
'''

for i in range(1, 6):
    integer_number = int(input("Enter a number: "))

    if (integer_number > 100 and integer_number < 200):
        print(f"You entered a number between 100 and 200\n")
    else:
        print(f"You entered a number outside the range of 100 to 200.\n")

