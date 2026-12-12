'''
(PT-BR) Questão 39. Escreva um algoritmo que calcule e mostre os 10 primeiros termos da série de Fibonacci:

1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233, 377, ...

(ENG) Question 39. Write an algorithm that calculates and displays the first 10 terms of the Fibonacci sequence:

1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233, 377, ...
'''

F1 = 1
F2 = 1
for i in range(1, 11):
    F3 = F1 + F2
    print(F1)
    F1 = F2
    F2 = F3
