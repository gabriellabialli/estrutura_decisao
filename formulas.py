lado1 = float(input("Digite o primeiro lado: "))
lado2 = float(input("Digite o segundo lado: "))
lado3 = float(input("Digite o terceito lado: "))

if (lado1 + lado2 > lado3 ) and (lado1 + lado3 > lado2) and (lado2 + lado3 > lado1):
    print("Os valores formam um triângulo!")

    if lado1 == lado2 == lado3:
        print("Tipo: Equilátero (3 lados iguais)")
    elif lado1 == lado2 or lado1 == lado3 or lado3 == lado2:
        print("Tipo: Isósceles (2 lados iguais)")
    else: 
        print("Tipo: Escaleno (3 lados diferentes)")

else:
    print("Os valores NÃO podem formar um triângulo.")