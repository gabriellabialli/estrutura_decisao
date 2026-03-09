a = float(input("Digite o primeiro número: "))
b = float(input("Digite o segundo número: "))
c = float(input("Digite o terceiro número: "))

if  a >= b and a >= c:
    maior = a
    if b >= c:
        meio = b 
        menor = c
    else: 
        meio = c
        menor = b
elif b >= a and b >= c:
    maior = b
    if a >= c:
        meio = a
        menor = c
    else:
        meio = c
        menor = a
else:
    maior = c
    if a >= b:
        meio = a 
        menor = b
    else:
        meio = b
        menor = a

print("-" * 35)
print(f"Ordem decrescente: {maior}, {meio}, {menor}")