
data = input("Digite uma data no formato dd/mm/aaaa: ")


fatias = data.split('/')


if len(fatias) != 3:
    print("Formato inválido! Use dd/mm/aaaa.")
else:
    dia = int(fatias[0])
    mes = int(fatias[1])
    ano = int(fatias[2])

    valida = False

  
    if mes in (1, 3, 5, 7, 8, 10, 12):
        if dia <= 31:
            valida = True
  
    elif mes in (4, 6, 9, 11):
        if dia <= 30:
            valida = True

    elif mes == 2:
 
        if (ano % 4 == 0 and ano % 100 != 0) or (ano % 400 == 0):
            if dia <= 29:
                valida = True
        elif dia <= 28:
            valida = True

    if valida and dia > 0 and mes > 0:
        print("Data Válida")
    else:
        print("Data Inválida")
