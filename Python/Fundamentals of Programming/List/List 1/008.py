import decimal

'''
(PT-BR) 8. Escreva um algoritmo que receba o valor do salario fixo e o total de vendas efetuadas
por um vendedor de uma loja durante o mês (em dinheiro). Sabendo que este vendedor ganha
15% de comissão sobre suas vendas efetuadas, informar o salario fixo e salário no final do mês.

(ENG) 8. Write an algorithm that takes as input the fixed salary and the total sales made
by a store salesperson during the month (in cash). Given that this salesperson earns
a 15% commission on their sales, calculate the fixed salary and the salary at the end of the month.
'''

fixedSalary = float(input("Enter the amount of the fixed salary: "))
sales = float(input("sales made: "))

comission = sales * 0.15
finalSalary = fixedSalary + comission

print(f"\nFixed Salary: {fixedSalary:.2f}\nFinal Salary: {finalSalary:.2f}")

print("\nfixed salary:",decimal.Decimal(fixedSalary))
print("final salary:",decimal.Decimal(finalSalary))

print("\n{:.2f} and {:.2f}".format(fixedSalary,finalSalary))