
import os.path
from models import Conta

#ARQ = r"C:\Users\gabriel.viana\Downloads\Banco-1\Banco\contas.csv"

ARQ = "contas.csv"
DIR = os.path.dirname(os.path.abspath(__file__))
ARQ = os.path.join(DIR, ARQ)

def ler_contas():
   contas = []
   try:
        with open(ARQ, "r", encoding="utf-8") as arquivo:
           linha = arquivo.readline
           
           for linha in arquivo:
             
              campos = linha.split(",")
              id, nome, saldo = int(campos[0]),campos[1], float(campos[2])
              contas.append(Conta(id, nome, saldo))
             
   except: 
        print("Erro leitura arquivo")

def ler_contas2():
   contas = []
   try:
        with open(ARQ, "r", encoding="utf-8") as arquivo:
           linha = arquivo.readline
           while(linha != ""):
              linha = linha.strip("\n")
              campos = linha.split(",")
              id, nome, saldo = int(campos[0]),campos[1], float(campos[2])
              contas.append(Conta(id, nome, saldo))
              linha = arquivo.readline
   except: 
        print("Erro leitura arquivo")




def gravar_contas(contas):
    try:
       with open(ARQ, "w", encoding="utf-8") as arquivo:
        for conta in contas:
            arquivo.write(f"{conta.id},{conta.nome},{conta.saldo}\n")
    except Exception as  ex:
       print("Erro")

