#Faça um Programa que pergunte quanto você ganha por hora e o número de horas trabalhadas no mês. Calcule e mostre o total do seu salário no referido mês em euros .
valor_hora = float(input("Quanto ganhas por hora? "))
horas_trabalhadas = float(input("Quantas horas  trabalhas te este  mes? "))
salario = valor_hora * horas_trabalhadas
print(f"O total do seu salario no mes e: {salario} euros")
