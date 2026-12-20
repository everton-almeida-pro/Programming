import math

'''
(PT-BR) 6. Faça um algoritmo que recebe o valor do raio de um circulo e apresenta o valor da
área desse circulo.

(ENG) 6. Write an algorithm that takes the radius of a circle as input and returns the
area of that circle.
'''

radius = float(input("Enter the radius: "))

area = math.pi * radius * radius

print(f"\nArea: {area}")
print("Area:",area)
print("{}".format(area))