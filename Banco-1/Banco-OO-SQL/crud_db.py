from conexao import *
from models import *

def incluir_conta_db(conta):
    comando = "INSERT INTO  conta  VALUES (?, ?)"

    try: 
        conn = conectar()
        curso = conn.cursor()
        curso.execute(comando, (conta.nome, conta.saldo))
        conn.commit()
        
    except Exception as ex:
        print(ex)

    finally: 
        desconectar(conn)
    

def consultar_contas_db():
    comando = "SELEC * FROM conta;"
    
    contas = []

    try: 
        conn = conectar()
        curso = conn.cursor()
        curso.execute(comando)

        registros = curso.fetchall()

        for registro in registros:
            contas.append(Conta(registro[0], registro[1], registro[2]))

    except Exception as ex:
        print(ex)

    finally: 
        desconectar(conn)
    
    return contas

def consultar_conta_db(id):
    comando = "SELECT * FROM conta WHERE id = ?"
    conta = None 
    
    try: 
        conn = conectar()
        curso = conn.cursor()
        curso.execute(comando, (id,))

        registro = curso.fetchone()
        conta = Conta(registro[0], registro[1], registro[2])

    except Exception as ex:
        print(ex)

    finally: 
        desconectar(conn)

    return conta
