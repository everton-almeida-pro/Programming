'''
(PT-BR) 12. Fazer um algoritmo que calcule a média aritmética dos números 7, 8 e 9 e a média
nos números 4,5 e 6. Mostre a soma das duas médias a média das médias.

(ENG) 12. Write an algorithm that calculates the arithmetic mean of the numbers 7, 8, and 9, and the mean
of the numbers 4, 5, and 6. Display the sum of the two means as the mean of the means.
'''

ArithmeticMeanOne = (7 + 8 + 9) / 3
ArithmeticMeanTwo = (4 + 5 + 6) / 3

SumOfTheArithmeticMeans = ArithmeticMeanOne + ArithmeticMeanTwo
AverageOfOheArithmeticMeans = (ArithmeticMeanOne + ArithmeticMeanTwo) / 2

print(f"\nSum of the arithmetic means: {SumOfTheArithmeticMeans}\nAverage of the arithmetic means: {AverageOfOheArithmeticMeans}")

print("\nSum of the arithmetic means:",SumOfTheArithmeticMeans)
print("Average of the arithmetic means:",{AverageOfOheArithmeticMeans})

print("{} and {}".format(SumOfTheArithmeticMeans, AverageOfOheArithmeticMeans))