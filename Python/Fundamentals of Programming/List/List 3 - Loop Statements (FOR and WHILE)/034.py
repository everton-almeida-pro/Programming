'''
(PT-BR) Questão 34. Ler 10 valores, um de cada vez, e contar quantos deles estao no intervalo [10...50]
e quantos deles estao fora deste intervalo. Mostrar as quantidades calculadas.

(ENG) Question 34. Read 10 values, one at a time, and count how many of them are in the interval [10...50]
and how many are outside this interval. Display the calculated counts.
'''

within_the_range = 0

for i in range(1, 11):
    values = int(input("Enter a value: "))

    if (values >= 10 and values <= 50):
        within_the_range += 1

print(f"Quantity within the range: {within_the_range}")
print(f"Quantity outside the range: {10 - within_the_range}")
