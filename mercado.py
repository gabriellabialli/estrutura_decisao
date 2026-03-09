
print("--- Hipermercado Tabajara: Promoção de Carnes ---")
print("Escolha a carne: [1] Filé Duplo | [2] Alcatra | [3] Picanha")
opcao = input("Digite o número da opção desejada: ")
quantidade = float(input("Digite a quantidade (Kg): "))
cartao = input("A compra será no Cartão Tabajara? (S/N): ").upper()


nome_carne = ""
preco_kg = 0

if opcao == '1':
    nome_carne = "Filé Duplo"
    preco_kg = 4.90 if quantidade <= 5 else 5.80
elif opcao == '2':
    nome_carne = "Alcatra"
    preco_kg = 5.90 if quantidade <= 5 else 6.80
elif opcao == '3':
    nome_carne = "Picanha"
    preco_kg = 6.90 if quantidade <= 5 else 7.80
else:
    print("Opção de carne inválida!")
    nome_carne = None

if nome_carne:
    preco_total = quantidade * preco_kg
    
    desconto = 0
    tipo_pagamento = "Dinheiro/Outros"
    
    if cartao == 'S':
        tipo_pagamento = "Cartão Tabajara"
        desconto = preco_total * 0.05
    
    valor_a_pagar = preco_total - desconto

   
    print("\n" + "*"*35)
    print("        CUPOM FISCAL         ")
    print(f"Carne: {nome_carne}")
    print(f"Quantidade: {quantidade:.2f} Kg")
    print(f"Preço Total: R$ {preco_total:.2f}")
    print(f"Tipo de Pagamento: {tipo_pagamento}")
    print(f"Valor do Desconto: R$ {desconto:.2f}")
    print(f"VALOR A PAGAR: R$ {valor_a_pagar:.2f}")
    print("*"*35)