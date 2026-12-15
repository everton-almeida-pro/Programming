'''
(PT-BR) 10. Faça um algoritmo que mostra a quantidade de cédulas de um caixa eletrônico
de um banco. O algoritmo recebe como entrada o valor inteiro a ser sacado pelo cliente, em seguida
apresente a quantidade de cada cédula que o cliente deverá receber de forma que a quantidade
de cédulas seja o menor possível.

(ENG) 10. Write an algorithm that displays the number of bills dispensed by a bank’s
ATM. The algorithm takes as input the integer amount the customer wishes to withdraw, and then
displays the number of each denomination the customer will receive, such that the total
number of bills is as small as possible.
'''

value = int(input("Valor a ser sacado: "))

cells = [200, 100, 50, 20, 10, 5, 2]
quantity = []

for c in cells:
    q = value // c
    quantity.append(q)
    value -= q * c

if value != 0:
    print("Invalid withdrawal amount.")
else:
    print("\nNumber of bills: ")
    for i, c in enumerate(cells):
        if quantity[i] > 0:
            print(f"{quantity[i]} x R$ {c}")
    print(f"\nTotal number of ballots: {sum(quantity)}")   