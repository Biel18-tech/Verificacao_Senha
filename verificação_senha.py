senha = input("Digite sua senha: ")

tem_maiuscula = False
tem_numero = False
tem_especial = False

for letra in senha:
    if letra.isupper():
        tem_maiuscula = True
    if letra.isdigit():
        tem_numero = True
    if not letra.isalnum():
        tem_especial = True

if len(senha) >= 8 and tem_maiuscula and tem_numero and tem_especial:
    print("Senha aprovada")

else:
    print("Senha não aprovada. Motivos:")

    if len(senha) < 8:
        print("- Faltou ter 8 caracteres")

    if not tem_maiuscula:
        print("- Faltou uma letra maiuscula!")

    if not tem_numero:
        print("- Faltou um número")
        
    if not tem_especial:
        print("- Faltou um caractere especial")
        