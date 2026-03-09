sexo = input("Digite F para feminino e M para masculino: ")

sexo = sexo.upper()

if sexo == "F":
    print("F - Feminino")
elif sexo == "M":
    print("M - Masculino")
else:
    print("Sexo inválido!")

#se o 'upper' é usado para colocar as letras em maiúsculo, por que todas não ficaram?
#não deveriamos colocar o 'capitalize'? Somente a primeira letra maiúscula? 