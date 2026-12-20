"""
(PT-BR) 21. Escrever um algoritmo que leia três valores inteiros e verifique se els podem ser os
lados de um triãngulo. Se forem, informar qual tipo de triãngulo que els formam: equilátero,
isósceles ou escaleno.

• Propriedade: o comprimento de cada lado de um triângulo é menor do que a soma dos
comprimentos dos outros dois lados.

• Triângulo Equilátero: aquele que tem os comprimentos dos tr~es lados iguais;

• Triângulo Isóscele: aquele que tem os comprimentos de dois lados iguais. Portanto, todo
triângulo equilátero é também isósceles;

• Triângulo Escaleno: aquele que tem os comprimentos de seus três lados diferentes.

(ENG) 21. Write an algorithm that reads three integer values and checks whether they can be the
sides of a triangle. If so, determine what type of triangle they form: equilateral,
isosceles, or scalene.

• Property: The length of each side of a triangle is less than the sum of the
lengths of the other two sides.

• Equilateral Triangle: a triangle in which all three sides are of equal length;

• Isosceles Triangle: a triangle in which two sides are of equal length. Therefore, every
equilateral triangle is also isosceles;

• Scalene Triangle: a triangle in which the lengths of all three sides are different.
"""

integer_value_one = int(input("Enter a integer value one: "))
integer_value_two = int(input("Enter a integer value two: "))
integer_value_three = int(input("Enter a integer value three: "))

# • Equilateral Triangle
if (integer_value_one == integer_value_two == integer_value_three):
    
    print(f"Equilateral Triange: {integer_value_one} = {integer_value_two} = {integer_value_three}")
    print("Equilateral Triange: {} = {} = {}".format(integer_value_one, integer_value_two, integer_value_three))

else:

    print(f"It is not possible to form a triangle with these sides as its base.")
    print("It is not possible to form a triangle with these sides as its base.")


# • Isosceles Triangle
if ( (integer_value_one == integer_value_two) and (integer_value_three < integer_value_one) and (integer_value_three < integer_value_two) ):
    
    print(f"Isosceles Triange: {integer_value_one} = {integer_value_two} e {integer_value_three}")
    print("Isosceles Triange: {} = {} e {}".format(integer_value_one, integer_value_two, integer_value_three))

elif ( (integer_value_two == integer_value_three) and (integer_value_one < integer_value_two) and (integer_value_one < integer_value_three) ):

    print(f"Isosceles Triange: {integer_value_two} = {integer_value_three} e {integer_value_one}")
    print("Isosceles Triange: {} = {} e {}".format(integer_value_two, integer_value_three, integer_value_one))

elif ( (integer_value_three == integer_value_one) and (integer_value_two < integer_value_one) and (integer_value_two < integer_value_three) ):

    print(f"Isosceles Triange: {integer_value_three} = {integer_value_one} e {integer_value_two}")
    print("Isosceles Triange: {} = {} e {}".format(integer_value_three, integer_value_one, integer_value_two))

else:

    print(f"It is not possible to form a triangle with these sides as its base.")
    print("It is not possible to form a triangle with these sides as its base.")



# • Escalen Triangle
if ( (integer_value_one > integer_value_two > integer_value_three) and
    (integer_value_one != integer_value_two != integer_value_three) ):

    print(f"Isosceles Triange: {integer_value_one} ≠ {integer_value_two} ≠ {integer_value_three}")
    print("Isosceles Triange: {} ≠ {} ≠ {}".format(integer_value_one, integer_value_two, integer_value_three))

elif ( (integer_value_one > integer_value_three > integer_value_two) and
      (integer_value_one != integer_value_three != integer_value_two) ):

    print(f"Isosceles Triange: {integer_value_one} ≠ {integer_value_three} ≠ {integer_value_two}")
    print("Isosceles Triange: {} ≠ {} ≠ {}".format(integer_value_one, integer_value_three, integer_value_two))

elif ( (integer_value_two > integer_value_one > integer_value_three) and
      (integer_value_two != integer_value_one != integer_value_three) ):

    print(f"Isosceles Triange: {integer_value_two} ≠ {integer_value_one} ≠ {integer_value_three}")
    print("Isosceles Triange: {} ≠ {} ≠ {}".format(integer_value_two, integer_value_one, integer_value_three))

elif ( (integer_value_two > integer_value_three > integer_value_one) and
      (integer_value_one != integer_value_two != integer_value_three) ):

    print(f"Isosceles Triange: {integer_value_two} ≠ {integer_value_three} ≠ {integer_value_one}")
    print("Isosceles Triange: {} ≠ {} ≠ {}".format(integer_value_two, integer_value_three, integer_value_one))

elif ( (integer_value_three > integer_value_two > integer_value_one) and
      (integer_value_three != integer_value_two != integer_value_one) ):

    print(f"Isosceles Triange: {integer_value_three} ≠ {integer_value_two} ≠ {integer_value_one}")
    print("Isosceles Triange: {} ≠ {} ≠ {}".format(integer_value_three, integer_value_two, integer_value_one))

elif ( (integer_value_three > integer_value_one > integer_value_two) and
      (integer_value_three != integer_value_one != integer_value_two) ):

    print(f"Isosceles Triange: {integer_value_three} ≠ {integer_value_one} ≠ {integer_value_two}")
    print("Isosceles Triange: {} ≠ {} ≠ {}".format(integer_value_three, integer_value_one, integer_value_two))

else:

    print(f"It is not possible to form a triangle with these sides as its base.")
    print("It is not possible to form a triangle with these sides as its base.")