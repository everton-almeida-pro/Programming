"""
(PT-BR) 11. Faça um algoritmo que auxiliará um funcionário de um caixa de supermercado. O
algoritmo deverá receber como entrada o valor da compra do cliente e o valor pago pelo cliente,
em seguida o algoritmo deverá apresentar o troco da compra, de forma que o mesmo deve
apresentar a quantidade de cédulas e moedas para compor o troco do cliente.

(PT-BR) 11. Write an algorithm to assist a supermarket cashier. The
algorithm should take as input the total cost of the customer’s purchase and the amount paid by the customer;
it should then calculate the change for the purchase, specifying
the number of bills and coins that make up the customer’s change.
"""

buy = float(input("Valor da compra: "))
pay = float(input("Valor pago: "))

if pay < buy:
    print("Valor pago insuficiente.")
else:
    change = round((pay - buy) * 100)  # converte para centavos (int)

    itens = [
        (20000, "R$ 200,00"),
        (10000, "R$ 100,00"),
        (5000,  "R$ 50,00"),
        (2000,  "R$ 20,00"),
        (1000,  "R$ 10,00"),
        (500,   "R$ 5,00"),
        (200,   "R$ 2,00"),
        (100,   "R$ 1,00"),
        (50,    "R$ 0,50"),
        (25,    "R$ 0,25"),
        (10,    "R$ 0,10"),
        (5,     "R$ 0,05"),
        (1,     "R$ 0,01"),
    ]

    print(f"\nChange: R$ {change / 100:.2f}")
    print("-" * 25)

    total_number_of_itens = 0
    for value, nome in itens:
        q = change // value
        if q > 0:
            print(f"{q} x {nome}")
            total_number_of_itens += q
        change -= q * value

    print(f"\nTotal number of items: {total_number_of_itens}")
    print("\nTotal number of items: ", total_number_of_itens)
    print("\nTotal number of items:{}".format(total_number_of_itens))