'''
(PT-BR) 13. O preço de um automóvel é calculada pela soma do preço da fábrics, o preço dos
impostos (45% do preço de fábrica) e a porcentagem do revendedor (28% do preço de fábrica).
Fazer um algoritmo que leia o preço de fábrica. Calcule e mostre o preço final do carro.

(ENG) 13. The price of a car is calculated as the sum of the manufacturer's price, the
taxes (45% of the manufacturer's price), and the dealer's markup (28% of the manufacturer's price).
Write an algorithm that reads the manufacturer's price. Calculate and display the final price of the car.
'''

manufacturesPrice = float(input("Check the manufacturer's price: "))
taxes = manufacturesPrice * 0.45
markup = manufacturesPrice * 0.28

priceOfTheCar = manufacturesPrice + taxes + markup

print(f"\nThe final price of the car: {priceOfTheCar}")
print("the final price of the car:",priceOfTheCar)
print("{}".format(priceOfTheCar))