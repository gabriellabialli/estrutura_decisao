
n1 = float(input("Digite o primeiro número: "))
n2 = float(input("Digite o segundo número: "))
print("Escolha a operação: [1]+  [2]-  [3]* [4]/")
operacao = input("Operação: ")

resultado = 0
if operacao == '1':
    resultado = n1 + n2
elif operacao == '2':
    resultado = n1 - n2
elif operacao == '3':
    resultado = n1 * n2
elif operacao == '4':
    if n2 != 0:
        resultado = n1 / n2
    else:
        print("Erro: Divisão por zero!")
        resultado = None
else:
    print("Operação inválida!")
    resultado = None


if resultado is not None:
   
    if resultado % 2 == 0:
        par_impar = "Par"
    else:
        par_impar = "Ímpar"

    
    if resultado >= 0:
        pos_neg = "Positivo"
    else:
        pos_neg = "Negativo"

   
    if resultado == round(resultado):
        int_dec = "Inteiro"
    else:
        int_dec = "Decimal"

    
    print("\n" + "="*35)
    print(f"Resultado da operação: {resultado}")
    print(f"O número é: {par_impar}, {pos_neg} e {int_dec}")
    print("="*35)