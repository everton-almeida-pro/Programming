"""
(PT-BR) 23. Escreva um algoritmo para calcular as raizes de uma equação do 2º grau pela
fórmula x = (-b ± √(D)) / (2a), onde D = (b² - 4ac) é o discriminante da equação.

Para o discriminante há três possíveis situações:

a) Se D < 0, não há solução real, pois não existe raiz quadrada de número negativo.

b) Se D = 0, há duas solluções iguais: x₁ = x₂ = (-b) / (2a).

c) Se D > 0, há duas soluções reais e diferentes: x₁ e x₂.

(ENG) 23. Write an algorithm to calculate the roots of a quadratic equation using the
formula x = (-b ± √(D)) / (2a), where D = (b² - 4ac) is the discriminant of the equation.

There are three possible cases for the discriminant:

a) If D < 0, there are no real solutions, since there is no square root of a negative number.

b) If D = 0, there are two equal solutions: x₁ = x₂ = (-b) / (2a).

c) If D > 0, there are two real and distinct solutions: x₁ and x₂.
"""

a = int(input("Enter a value a: "))
b = int(input("Enter a value b: "))
c = int(input("Enter a value c: "))

D = b * b - 4 * a * c

if (D < 0):

    x1 = ( -b - (D)**(1/2) ) / (2 * a)
    x2 = ( -b + (D)**(1/2) ) / (2 * a)

    print(f"There are no real solutions: x1 = {x1:.3f} and x2 = {x2:.3f}")
    print("There are no real solutions: x1 = {:.3f} and x2 = {:.3f}".format(x1, x2))

elif (D == 0):

    x1 = ( -b - (D)**(1/2) ) / (2 * a)
    x2 = ( -b + (D)**(1/2) ) / (2 * a)
    
    print(f"There are two equal solutions: x1 = {x1:.3f} and x2 = {x2:.3f}")
    print("There are two equal solutions: x1 = {:.3f} and x2 = {:.3f}".format(x1, x2))

else:

    x1 = ( -b - (D)**(1/2) ) / (2 * a)
    x2 = ( -b + (D)**(1/2) ) / (2 * a)
    
    print(f"There are two real and distinct solutions: x1 = {x1:.3f} and x2 = {x2:.3f}")
    print("There are two real and distinct solutions: x1 = {:.3f} and x2 = {:.3f}".format(x1, x2))