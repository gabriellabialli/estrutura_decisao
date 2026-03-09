
kg_morango = float(input("Digite a quantidade de morangos (Kg): "))
kg_maca = float(input("Digite a quantidade de maçãs (Kg): "))


if kg_morango <= 5:
    preco_morango = 2.50
else:
    preco_morango = 2.20

if kg_maca <= 5:
    preco_maca = 1.80
else:
    preco_maca = 1.50


total_kg = kg_morango + kg_maca
valor_morango = kg_morango * preco_morango
valor_maca = kg_maca * preco_maca
valor_total = valor_morango + valor_maca

if total_kg > 8 or valor_total > 25:
    desconto = valor_total * 0.10
    valor_total = valor_total - desconto


print("\n" + "-"*30)
print(f"Morangos: {kg_morango} Kg -> R$ {valor_morango:.2f}")
print(f"Maçãs:    {kg_maca} Kg -> R$ {valor_maca:.2f}")
print(f"Total Kg: {total_kg} Kg")
print(f"VALOR A PAGAR: R$ {valor_total:.2f}")
print("-"*30)
