
saque = int(input("Digite o valor do saque (Mínimo R$ 10, Máximo R$ 600): "))


if saque < 10 or saque > 600:
    print("Valor inválido para saque!")
else:
    valor_restante = saque

    
    notas100 = valor_restante // 100
    valor_restante %= 100

   
    notas50 = valor_restante // 50
    valor_restante %= 50

    
    notas10 = valor_restante // 10
    valor_restante %= 10

    
    notas5 = valor_restante // 5
    valor_restante %= 5

    notas1 = valor_restante

    print(f"\nPara sacar a quantia de R$ {saque}:")
    if notas100 > 0: print(f"- {notas100} nota(s) de R$ 100")
    if notas50 > 0:  print(f"- {notas50} nota(s) de R$ 50")
    if notas10 > 0:  print(f"- {notas10} nota(s) de R$ 10")
    if notas5 > 0:   print(f"- {notas5} nota(s) de R$ 5")
    if notas1 > 0:   print(f"- {notas1} nota(s) de R$ 1")
