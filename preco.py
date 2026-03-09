p1 = float(input("Preço do primeiro produto: R$ "))
p2 = float(input("Preço do segundo produto: R$ "))
p3 = float(input("Preço do terceiro produto: R$ "))

if p1 <= p2 and p1 <= p3:
    escolha = "o primeiro produto"
    preco = p1
elif p2 <= p1 and p2 <= p3:
    escolha = "o segundo produto"
    preco = p2
else:
    escolha = "o terceiro produto"
    preco = p3

print("-" * 35)
print(f"Você deve comprar {escolha}, pois custa apanas R$ {preco}")