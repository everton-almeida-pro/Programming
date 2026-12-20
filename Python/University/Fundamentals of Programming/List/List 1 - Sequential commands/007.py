import math

'''
(PT-BR) 7. Fazer um algoritmo que calcule e mostre a área e o volume de um cilindro.

(ENG) 7. Write an algorithm that calculates and displays the area and volume of a cylinder.
'''

radius = float(input("Enter the radius: "))
height = float(input("Enter the height: "))

area = 2 * math.pi * radius * (height + radius)
volume = math.pi * radius * radius * height

print(f"\nArea: {area}\nVolume: {volume}")

print("\nArea:",area)
print("Volume:",volume)

print("\n{} and {}".format(area, volume))