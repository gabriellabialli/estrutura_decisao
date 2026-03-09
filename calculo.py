valor_hora = float(input("Digite o valor da sua hora: R$ "))
horas_trabalhadas = float(input("Digite o valor das horas trabalhadas no mês: "))

salario_bruto = valor_hora * horas_trabalhadas

if salario_bruto <= 900:
    percentual_ir = 0
elif salario_bruto <= 1500:
    percentual_ir = 5
elif salario_bruto <= 2500:
    percentual_ir = 10
else: 
    percentual_ir = 20

valor_ir = salario_bruto * (percentual_ir / 100)
valor_iss = salario_bruto * 0.10
valor_fgts = salario_bruto * 0.11
sindicato = salario_bruto * 0.03

total_descontos = valor_ir + valor_iss + sindicato
salario_liquido = salario_bruto - total_descontos

print("\n" + "="*40)
print(f"Slaário bruto: ({valor_hora} * {horas_trabalhadas}) : R$ {salario_bruto:.2f}")
print(f"(-) IR {percentual_ir}%         : R$ {valor_ir:.2f}")
print(f"(-) INSS (10%)          : R$ {valor_iss:.2f}")
print(f"(-) Sindicato (3%)      : R$ {sindicato:.2f}")  
print(f"FGTS(-) FGTS (11%)      : R$ {valor_fgts:.2f}")
print(f"Total de descontos      : R$ {total_descontos:.2f}")
print(f"Salário liquido         : R$ {salario_liquido:.2f}")
print("=" * 40)