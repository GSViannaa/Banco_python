from util import *

def pesquisar_conta(id, contas):
    conta_procurada = []
    for conta in contas:
        if (conta[0] == id):
            conta_procurada = conta
            break
    return conta_procurada

def incluir_conta(contas):
    id = entrar_inteiro("Entre com o id: ")
    conta_procurada = pesquisar_conta(id, contas)
    if (conta_procurada): # if (conta_procurada != []):
        print("Erro: id já existe")
        return
    nome = input("Entre com o nome: ")
    saldo = entrar_real("Entre com o saldo: ")
    conta = [id, nome, saldo]
    contas.append(conta)

def excluir_conta(contas):
    id =  entrar_inteiro("Entre com o id: ")
    conta_procurada = pesquisar_conta(id, contas)
    if (not conta_procurada): # if (conta_procurada == []):
        print("Erro: conta não existe")
        return
    contas.remove(conta_procurada)

def consultar_conta(contas):
    id =  entrar_inteiro("Entre com o id: ")
    conta = pesquisar_conta(id, contas)
    if (not conta): # if (conta_procurada == []):
        print("Erro: conta não existe")
        return
    print(conta[0], conta[1], conta[2])

def consultar_contas(contas):
    for conta in contas:
        print(conta[0], conta[1], conta[2])

def alterar_saldo(conta):
    oper = input("[C]rédito ou [D]ébito: ").upper()
    if (oper not in ["C", "D"]):
        print("Erro: operação inválida")
        return
    valor = entrar_real("Entre com o valor: ")
    if (oper == "C"):
        conta[2] += valor
    else:
        conta[2] -= valor

def alterar_conta(contas):
    id =  entrar_inteiro("Entre com o id: ")
    conta_procurada = pesquisar_conta(id, contas)
    if (not conta_procurada): # if (conta_procurada == []):
        print("Erro: conta não existe")
        return
    alterar_saldo(conta_procurada)