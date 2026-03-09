letra = input("Digite uma vogal ou consoante: ")

letra = letra.lower()

if len(letra) != 1 or not letra.isalpha():
    print("Por favor, digite apenas UMA letra válida.")
elif letra in "aeiou":
    print(f"A letra {letra} é uma VOGAL.")
else:
    print(f"A letra {letra} é uma CONSOANTE.") 