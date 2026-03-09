
numero = int(input("Digite um número inteiro menor que 1000: "))

if numero >= 1000 or numero < 0:
    print("Número inválido! Deve ser entre 0 e 999.")
else:
    
    centenas = numero // 100
    dezenas = (numero % 100) // 10
    unidades = numero % 10

    
    txt_c = "centena" if centenas == 1 else "centenas"
   
    txt_d = "dezena" if dezenas == 1 else "dezenas"
    
    txt_u = "unidade" if unidades == 1 else "unidades"

    resultado = []

    if centenas > 0:
        resultado.append(f"{centenas} {txt_c}")
    
    if dezenas > 0:
        resultado.append(f"{dezenas} {txt_d}")
    
    if unidades > 0:
        resultado.append(f"{unidades} {txt_u}")

 
    if len(resultado) == 3:
        print(f"{numero} = {resultado[0]}, {resultado[1]} e {resultado[2]}")
    elif len(resultado) == 2:
        print(f"{numero} = {resultado[0]} e {resultado[1]}")
    elif len(resultado) == 1:
        print(f"{numero} = {resultado[0]}")
    else:
        print(f"{numero} = 0 unidades")



