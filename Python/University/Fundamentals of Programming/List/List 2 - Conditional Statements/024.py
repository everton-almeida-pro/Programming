"""
(PT-BR) 24. Escreva um programa que calcule o Valor a Pagar pela conta de energia elétrica
para uma determinada Classe Consumidora. Veja as informações a seguir:

a. O programa deve receber como dados de entrada: o tipo da Classe Consumidora, (conforme
definido na Tabela 1) e o Consumo em quilowatts / hora (KWh);

b. O cálculo do Valor do Fornecimento (VF), em Reais (R$), é definido pela seguinte fórmula:
VF = Consumo * Tarifa, onde a tarifa é definida na Tabela 1, conforme a classe consumidora;

c. O Valor a pagar (VP) é definido pela seguinte fórmula: VP = VF + ICMS, onde a taxa de
ICMS é calculada aplicando uma aliquota de 30% ao valor do fornecimento (ICMS = 0.3 * VF)

Tabela 1: Tarifa de cada Classe consumidora.

CLASSE CONSUMIDORA | TARIFA(R$)
A - 0.5 (R$)
B - 0.8 (R$)
C - 1.0 (R$)

(PT-BR) 24. Write a program that calculates the Amount Due for an electricity bill
for a given Consumer Class. Consider the following information:

a. The program must receive the following as input data: the type of Consumer Class (as
defined in Table 1) and the Consumption in kilowatt-hours (kWh);

b. The Supply Amount (VF), in Reais (R$), is calculated using the following formula:
VF = Consumption * Rate, where the rate is defined in Table 1 according to the consumer class;

c. The Amount Due (VP) is calculated using the following formula: VP = VF + ICMS, where the
ICMS is calculated by applying a rate of 30% to the supply value (ICMS = 0.3 * VF)

Table 1: Rates for Each Consumer Class.

CONSUMER CLASS | RATE (R$)
A - 0.5 (R$)
B - 0.8 (R$)
C - 1.0 (R$)
"""

consumer_clas = str(input("The type of Consumer Clas: "))
consumption = float(input("The Consumption in kilowatt-hours (kWh): "))

if (consumer_clas == 'A' or consumer_clas == 'a'):

    rate = 0.5
    VF = consumption * rate
    ICMS = 0.3 * VF
    VP = VF * ICMS

    print(f"Rate: {rate}")
    print(f"VF: {VF}")
    print(f"ICMS: {ICMS}")
    print(f"VP: {VP}")

elif (consumer_clas == 'B' or consumer_clas == 'b'):

    rate = 0.8
    VF = consumption * rate
    ICMS = 0.3 * VF
    VP = VF * ICMS

    print(f"Rate: {rate}")
    print(f"VF: {VF}")
    print(f"ICMS: {ICMS}")
    print(f"VP: {VP}")

elif (consumer_clas == 'C' or consumer_clas == 'c'):

    rate = 1.0
    VF = consumption * rate
    ICMS = 0.3 * VF
    VP = VF * ICMS

    print(f"Rate: {rate}")
    print(f"VF: {VF}")
    print(f"ICMS: {ICMS}")
    print(f"VP: {VP}")