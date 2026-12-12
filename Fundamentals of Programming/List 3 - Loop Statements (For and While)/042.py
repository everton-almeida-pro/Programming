'''
(PT-BR) Questão 42. Escreva um algoritmo que leia os valores das variáveis X e A
e calcule o valor de S dado por:

S = ( (1/A) ∗ (20/X) ) + ( (2/(A − 1)) ∗ (19/(X^2)) ) + ( (3/(A − 2)) ∗ (18/(X^3)) ) + ... +
( (20/(A − 19)) ∗ (1/(X^20)) )

(ENG) Question 42. Write an algorithm that reads the values of the variables X and A
and calculates the value of S given by:

S = ( (1/A) ∗ (20/X) ) + ( (2/(A − 1)) ∗ (19/(X^2)) ) + ( (3/(A − 2)) ∗ (18/(X^3)) ) + ... +
( (20/(A − 19)) ∗ (1/(X^20)) )
'''

S = 0
X = int(input("Enter a value for X: "))
A = int(input("Enter a value for A: "))

for i in range(1, 21):
    S += ( (i)/(A - i + 1)) * ((21 - i)/(X**i) )

print(f"S = {S}")