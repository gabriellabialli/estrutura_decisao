nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))

media = (nota1 + nota2) / 2 

if media >= 9.0:
    conceito = "A"
elif media >= 7.5:
    conceito = 'B'
elif media >= 6.0:
    conceito = 'C'
elif media >= 4.0:
    conceito = 'E'
else: 
    conceito = 'F'

if conceito in "ABC":
    situacao = "APROVADO!"
else:
    situuacao = "REPROVADO."

print("\n" + "="*30)
print(f"Nota 1: {nota1} | Nota 2: {nota2} ")
print(f"Média: {media:.1f}")
print(f"Conceito: {conceito}")
print(f"Situação: {situacao}")
print("=" * 30 )