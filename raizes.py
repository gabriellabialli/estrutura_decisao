import math

a = float(input("Digite o valor de a: "))

if a == 0:
    print("O valor de 'a' é zero. A equação não é do segundo grau. Progrma encerrado.")
else: 
    b = float(input("Digite o valor de b: "))
    c = float(input("Digite o valor de c: "))

    delta = (b**2) - (4 * a * c)
    print(f"\nDelta calculado: {delta:.2f}")

    if delta < 0:
        print("O delta é negativo. A equação não possuui raízes reais.")

    elif delta == 0:
        raiz = -b / (2 * a)
        print(f"O delta é zero. A equação possui uma raíz real. {raiz:.2f}")

    else:
        raiz1 = (-b + math.sqrt(delta)) / ( 2 * a)
        raiz2 = (-b + math.sqrt(delta)) / ( 2 * a)
        print(f"O delta é positivo. As eaízes são: ")
        print(f"Raíz 1: {raiz1:.2f}")
        print(f"Raíz 2: {raiz2:.2f}")
     
    
