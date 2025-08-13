erros = 0

while True:
    usuario = input("Informe seu usuário: ")
    senha = input ("Informe sua senha: ")
    if usuario == "admin" and senha == "admin":
        print("Logado com sucesso")
        break
    else:
        erros += 1
        if erros == 4:
            print("Usuário bloqueado!")
            break
        elif erros == 3:
            print("Última tentativa!")
        else:
            print("Dados inválidos! Tente novamente!")
       
        
