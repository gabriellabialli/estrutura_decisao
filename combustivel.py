
litros = float(input("Digite a quantidade de litros vendidos: "))
tipo = input("Tipo de combustível (A-álcool, G-gasolina): ").upper()


preco_gasolina = 2.50
preco_alcool = 1.90

valor_total = 0


if tipo == 'A':
  
    if litros <= 20:
        percentual_desconto = 3
    else:
        percentual_desconto = 5
    
    preco_com_desconto = preco_alcool * (1 - percentual_desconto / 100)
    valor_total = litros * preco_com_desconto

elif tipo == 'G':
  
    if litros <= 20:
        percentual_desconto = 4
    else:
        percentual_desconto = 6
    
    preco_com_desconto = preco_gasolina * (1 - percentual_desconto / 100)
    valor_total = litros * preco_com_desconto

else:
    print("Tipo de combustível inválido!")
    valor_total = None

if valor_total is not None:
    print("-" * 35)
    print(f"Combustível: {'Álcool' if tipo == 'A' else 'Gasolina'}")
    print(f"Quantidade: {litros} litros")
    print(f"Valor total a pagar: R$ {valor_total:.2f}")
    print("-" * 35)