import os.path
import sqlite3


BANCO = r"C:\Users\gabriel.viana\Downloads\sqlite-tools-win-x64-3500400\banco.db"

def conectar():
    conn = None
    
    try:
        conn = sqlite3.connect(BANCO)
    except Exception as ex:
        print(ex)

    return conn

def desconectar(conn):
    if conn: 
        conn.close()     