'''
(PT-BR) Questão 37. Calcular o valor de S dado pela sequência:

S = 1 + 3/2 + 5/3 + 7/4 + ... + 99/50

(ENG) Question 37. Calculate the value of S given by the sequence:

S = 1 + 3/2 + 5/3 + 7/4 + ... + 99/50
'''

S = 0
odd = 0

for i in range(1, 51):
    odd = 2*i - 1
    S += odd / i

print(f"S = {S}")