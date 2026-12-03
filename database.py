import mysql.connector
from mysql.connector import Error
# ELE QUE SE CONECTA ->->
def conectar():
    try:
        conexao = mysql.connector.connect(
        host="localhost", # ENDEREÇO - MINHA MÁQUINA
        user="root", # USUÁRIO
        password="senai", # SENHA
        database="estodolist" # DATABASE CRIADO
        )

        cursor = conexao.cursor(dictionary=True)
# SE CONECTA COM O BANCO DE DADOS E O CURSOR É O OPERADOR QUE MANIPULA O BANCO DE DADOS

        return conexao, cursor
        # RETORNA DUAS INFORMAÇÕES: CONEXÃO E CURSOR
    except Error as erro:
        print(f"ERRO! Falha ao se conectar com o banco de dados: {erro}")
        return None, None

# TRY: TENTA SE CONECTAR COM O BANCO; EXCEPT: ERRO!; FINALLY: ELE ENCERRA DANDO CERTO OU ERRO       

# FUNÇÃO INSERIR TAREFA 
def inserir_tarefa(nome_tarefa,descricao,categoria,data_prazo,prioridade):
    conexao, cursor = conectar() # SE CONECTAR COM O BD

    # VERIFICA SE A CONEXÃO FUNCINOU
    if conexao is None:
        return False

    try:
        # %s SQL PARAMETRIZADO para evitar SQL injection
        sql = "INSERT INTO tarefa (nomeTarefa,descricao,categoria,dataPrazo,prioridade) VALUES (%s, %s, %s, %s, %s)"
        # INSIRA NA TABELA TAREFA ESSES CAMPOS DE CIMA ()
        # %s BLOQUEIA TODOS OS TIPOS DE "sql injection" (ATAQUE HACKER)
        cursor.execute(sql,(nome_tarefa,descricao,categoria,data_prazo,prioridade)) # EXECUTA O SQL PARAMETRIZADO E PASSA OS PARÂMETROS DA FUNÇÃO
        # CONFIRMA AS ALTERAÇÕES
        conexao.commit()
        # RETORNAR TRUE PARA A FUNÇÃO PRINCIPAL
        return True 
    except Error as erro:
        prioridade(f"ERRO! Falha ao inserir a tarefa:{erro}")
        return False 
    finally:
        cursor.close()
        conexao.close()

# RETORNA AS TAREFAS CADASTRADAS NO BANCO DE DADOS 
def consultar_tarefa():

    # CHAMA A FUNÇÃO CONECTAR
    conexao, cursor = conectar()

    # VERIFICA SE A CONEXÃO FALHOU
    if conexao is None:
        return [] # LISTA VAZIA 

    try: # TENTE EXECUTAR O COMANDO SQL
        # SELECIONE TODAS AS COLUNAS DA(origem) TABELA TAREFA; 
        #SELECT = CONSULTA 
        sql = """
              SELECT
                idTarefa AS idtarefa,  
                dataPrazo AS data_prazo,
                nomeTarefa AS nome_tarefa,
                statusTarefa AS status,
                descricao,
                categoria,
                prioridade
              FROM tarefa
              """
        # EXECUTA O COMANDO DA VARIÁVEL SQL
        cursor.execute(sql)

        # BUSCAR TODAS AS LINHAS DA CONSULTA EXECUTADA
        tarefas = cursor.fetchall()
        # RETORNA PARA A PROGRAMAÇÃO PRINCIPAL AS TAREFAS 
        return tarefas # LISTA DE DICIONÁRIO
        
    except Error as erro: # SE DER ERRO
        print(f"ERRO! Falha ao listar as tarefas: {erro}")
        return [] # RETORNA LISTA VAZIA EM CASO DE ERRO

    finally: # FINALIZAR SEMPRE
        cursor.close() # ENCERRA O CURSOR 
        conexao.close() # ENCERRA A CONEXÃO

# ESSA FUNÇÃO MARCA COMO CONCLUÍDA A TAREFA INDICADA 
def concluir_tarefa(idtarefa):

    conexao, cursor = conectar()

    if conexao is None:
        return False 

    try:
        sql = "UPDATE tarefa SET statusTarefa = 'Concluída' WHERE idTarefa = %s"
        cursor.execute(sql,(idtarefa,))

        conexao.commit() # CONFIRMA A ALTERAÇÃO NOS DADOS

        return True 

    except Error as erro:
        print(f"ERRO! Falha ao concluir a tarefa: {erro}")
        return False # RETORNA FALSO EM CASO DE ERRO

    finally:
        cursor.close()
        conexao.close()

def reabrir_tarefa(idtarefa):
    conexao, cursor = conectar()
    if conexao is None:
        return False

    try:
        sql = "UPDATE tarefa SET statusTarefa = 'Pendente' WHERE idTarefa = %s"
        cursor.execute(sql,(idtarefa,))
        conexao.commit() # CONFIRMA ALTERAÇÕES

        return True

    except Error as erro:
        print(f"ERRO! Falha ao concluir a tarefa: {erro}")
        return False

    finally:
        cursor.close()
        conexao.close()

# ESSA FUNÇÃO IRA EDITAR AS INFORMAÇÕES DA TAREFA INDICADA 
def alterar_tarefa(idtarefa,nome_tarefa,descricao,categoria,data_prazo,prioridade):

    conexao, cursor = conectar()

    if conexao is None:
        return False 

    try:
        sql = "UPDATE tarefa SET nomeTarefa = %s, descricao = %s, categoria = %s, dataPrazo = %s, prioridade = %s WHERE idTarefa = %s"
        cursor.execute(sql,(nome_tarefa, descricao, categoria, data_prazo, prioridade, idtarefa))

        conexao.commit() # CONFIRMA A ALTERAÇÃO NOS DADOS

        return True 

    except Error as erro:
        print(f"ERRO! Falha ao editar a tarefa: {erro}")
        return False # RETORNA FALSO EM CASO DE ERRO

    finally:
        cursor.close()
        conexao.close()

def apagar_tarefa(idtarefa):

        conexao, cursor = conectar()
    
        if conexao is None:
            return False 
    
        try:
            sql = """
                DELETE FROM tarefa WHERE idTarefa = %s        
            """
            cursor.execute(sql,(idtarefa,))
            conexao.commit() # CONFIRMA A ALTERAÇÃO NOS DADOS
    
            return True 
    
        except Error as erro:
            print(f"ERRO! Falha ao excluir a tarefa: {erro}")
            return False # RETORNA FALSO EM CASO DE ERRO
    
        finally:
            cursor.close()
            conexao.close()

def buscar_tarefa(idtarefa):
    conexao, cursor = conectar()
    if conexao is None:
        return None
    try:
        sql = """
              SELECT idTarefa AS idtarefa, dataPrazo AS data_prazo, nomeTarefa AS nome_tarefa, statusTarefa AS status, descricao, categoria,prioridade
              FROM tarefa WHERE idTarefa = %s  
              """
        cursor.execute(sql, (idtarefa,))
        return cursor.fetchone() # UM DICIONARIO, OU NONE SE NAO EXISTIR
    except Error as erro:
        print(f"ERRO! Falha ao buscar a tarefa: {erro}")
        return None
    
    finally:
        cursor.close()
        conexao.close()

