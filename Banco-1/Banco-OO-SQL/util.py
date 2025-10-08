def entrar_inteiro(msg):
   
 while (True):
       
    try:
        opcao = int(input(msg))
        break
    except ValueError as e:
        print("Erro: Valor invalido")

 return opcao

def entrar_real(msg):
   
 while (True):
       
    try:
        opcao = float(input(msg))
        break
    except ValueError as e:
        print("Erro: Valor invalido")

 return opcao
       