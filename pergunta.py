print("--- Interrogatório Policial ---")
print("Responda com 'S' para Sim ou 'N' para Não\n")

pontos = 0

p1 = input("1. Telefonou para a vítima? ").upper()
if p1 == 'S': pontos += 1

p2 = input("2. Esteve no local do crime? ").upper()
if p2 == 'S': pontos += 1

p3 = input("3. Mora perto da vítima? ").upper()
if p3 == 'S': pontos += 1

p4 = input("4. Devia para a vítima? ").upper()
if p4 == 'S': pontos += 1

p5 = input("5. Já trabalhou com a vítima? ").upper()
if p5 == 'S': pontos += 1

print("\n" + "="*30)
if pontos == 5:
    print("Classificação: ASSASSINO")
elif pontos >= 3:
    print("Classificação: CÚMPLICE")
elif pontos == 2:
    print("Classificação: SUSPEITA")
else:
    print("Classificação: INOCENTE")
print("="*30)