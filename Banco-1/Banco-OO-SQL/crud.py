from util import *
from models import Conta
from crud_db import *
from tabulate import tabulate 



def incluir_conta(contas):
    id = entrar_inteiro("Entre com o id: ")
    conta_procurada = pesquisar_conta(id, contas)
    if (conta_procurada): # if (conta_procurada != []):
        print("Erro: id já existe")
        return
    nome = input("Entre com o nome: ")
    saldo = entrar_real("Entre com o saldo: ")
    contas.append(Conta(id, nome, saldo))

def excluir_conta(contas):
    id =  entrar_inteiro("Entre com o id: ")
    conta_procurada = pesquisar_conta(id, contas)
    if (not conta_procurada): # if (conta_procurada == []):
        print("Erro: conta não existe")
        return
    contas.remove(conta_procurada)

def consultar_conta():
    
    id =  entrar_inteiro("Entre com o id: ")
    conta = consultar_conta_db()

    if (not conta): # if (conta_procurada == []):
        print("Erro: conta não existe")
        return
    print(conta)

def consultar_contas():
    contas = consultar_contas_db()

    tabela = [["ID", "Nome", "Saldo"]]

    for conta in contas:
        tabela.append([conta.id, conta.nome, conta.saldo])
    print(tabulate[tabela])

def alterar_saldo(conta):
    oper = input("[C]rédito ou [D]ébito: ").upper()
    if (oper not in ["C", "D"]):
        print("Erro: operação inválida")
        return
    valor = entrar_real("Entre com o valor: ")
    if (oper == "C"):
        conta.cretidar(valor)
    else:
        conta.debitar(valor)

def alterar_conta(contas):
    id =  entrar_inteiro("Entre com o id: ")
    conta_procurada = pesquisar_conta(id, contas)
    if (not conta_procurada): # if (conta_procurada == []):
        print("Erro: conta não existe")
        return
    alterar_saldo(conta_procurada)