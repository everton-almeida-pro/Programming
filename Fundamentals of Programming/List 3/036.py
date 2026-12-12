'''
(PT-BR) Questão 36. Calcular o valor de S dado pela sequência:

S = 1 + 1/2 + 1/3 + 1/4 + ... + 1/10

(ENG) Question 36. Calculate the value of S given by the sequence:

S = 1 + 1/2 + 1/3 + 1/4 + ... + 1/10
'''

S = 0

for i in range(1, 11):
    S += 1/i

print(f"S = {S}")