from util import *

def entrar_opcao():
  print("---- Menu ----")
  print("[1] - Incluir conta")
  print("[2] - Alterar conta")
  print("[3] - Excluir conta")
  print("[4] - Consultar conta")
  print("[5] - Consultar contas")
  print("[6] - Sair")

  opcao = entrar_inteiro("Escolha a opção:")

  return opcao

