# IMPORTAÇÕES
from datetime import date
from flask import Flask, render_template, request, session, redirect, flash
from database import (consultar_tarefa, inserir_tarefa, buscar_tarefa, concluir_tarefa, alterar_tarefa, apagar_tarefa, reabrir_tarefa)

app = Flask(__name__)
app.secret_key = "senai"

def validar_tarefa(nome, descricao, categoria, prazo, prioridade, prazo_atual=None):
    erros = []

    if len(nome) < 5 or len(nome) > 30 or nome.isdigit():
        erros.append("Nome: de 5 a 30 caracteres, não so números.")

    if len(descricao) > 100:
        erros.append("Descrição: no máximo 100 caracteres.")

    if len(categoria) < 5 or len(categoria) > 30 or categoria.isdigit():
        erros.append("Categoria: de 5 a 30 caracteres, não so números.")
        
    if prioridade not in ("ALTA", "MEDIA", "BAIXA"):
        erros.append("Prioridade inválida.")

    try:
        data = date.fromisoformat(prazo)
        if data < date.today() and prazo != prazo_atual:
            erros.append("Prazo: a data não pode ser no passado.")
    except ValueError: 
        erros.append("Prazo: informe uma data válida.")

    return erros


# DADOS DE ACESSO DO ADMIN
ADM_EMAIL = "emmanuel.chrischner.senai@gmail.com"
ADM_SENHA = "1234"


# VARIAVEL 
CATEGORIAS = ["Escola", "Trabalho", "Projetos", "Pessoal", "Video Game", "Outros"]


# ROTA INICIAL 
@app.route("/") # "/" PÁGINA INICIAL DO SITE - HOMEPAGE 
def home():
    if "login" not in session: # NAO PODE ABRIR A PAGINA INICIAL SEM FAZER LOGIN
        return redirect("/login") # RETORNA PARA FAZER LOGIN 

    

    # USUARIO LOGADO
    tarefas = consultar_tarefa()
    return render_template("index.html", tarefas=tarefas)

# ROTA DE LOGIN 
@app.route("/login", methods=["GET","POST"])
def login():
    if "login" in session: # VÁ DIRETO PARA A PAGINA INICIAL (EX: VÁ PARA O CINEMA)
        return redirect("/")

    if request.method == "GET":
        return render_template("login.html")
    # POST - n precisa do else

    email = request.form.get("email") # PEGANDO O EMAIL QUE ESTAVA NO FORM HTML
    senha = request.form.get("senha") # ESSA INFORMAÇÃO ESTA NO ATRIBUTO NAME 

    if email == ADM_EMAIL and senha == ADM_SENHA:
        session["login"] = True # CRIA A SESSAO LOGIN
        return redirect("/") # REDIRECIONA PARA A ROTA INICIAL
    else:
        return render_template("login.html", msgerro = "E-mail ou senha incorretas"
        "")


# TRATAMENTO DE ERRO - 404
@app.errorhandler(404)
def not_found(erro):
    return render_template("erro404.html")

# MOSTRAR O FORMULÁRIO 
@app.route("/adicionar", methods=["GET", "POST"])
def adicionar():
    if request.method == "GET":
        return render_template("formulario.html", categorias=CATEGORIAS, dados={}, erros={})

    nome_tarefa = request.form.get("nome_tarefa", "").strip()
    descricao = request.form.get("descricao", "").strip()
    categoria = request.form.get("categoria", "").strip()
    data_prazo = request.form.get("data_prazo", "").strip()
    prioridade = request.form.get("prioridade", "").strip()

    erros = validar_tarefa(nome_tarefa, descricao, categoria, data_prazo, prioridade)
    if erros:
        return render_template("formulario.html", categorias=CATEGORIAS, dados=request.form, erros=erros)

    if inserir_tarefa(nome_tarefa, descricao, categoria,data_prazo, prioridade):
        flash("Tarefa adicionada com sucesso!")
    else:
        flash("Não foi possível salvar. Confira a conexão com o banco.")
    return redirect("/")

@app.route("/concluir/<int:idtarefa>", methods=["GET", "POST"])
def concluir(idtarefa):
    if request.method == "GET":
        return redirect("/")

    tarefa = buscar_tarefa(idtarefa)
    if tarefa is None or tarefa["status"] == "Concluída":
        flash("Não há o que concluir nessa tarefa.")
    elif concluir_tarefa(idtarefa):
        flash("Tarefa concluída. Bom trabalho!")
    else:
        flash("Não foi possível concluir a tarefa.")
    return redirect("/")

@app.route("/reabrir/<int:idtarefa>", methods=["GET", "POST"])
def reabrir(idtarefa):
    if request.method == "GET":
        return redirect("/")

    tarefa = buscar_tarefa(idtarefa)
    if tarefa is None or tarefa["status"] != "Concluída":
        flash("Não foi possível reabrir a tarefa.")
    elif reabrir_tarefa(idtarefa):
        flash("Tarefa reaberta com sucesso.")
    else:
        flash("ERRO! Falha ao reabrir a tarefa.")
    return redirect("/")

@app.route("/excluir/<int:idtarefa>", methods=["GET", "POST"])
def excluir(idtarefa):
    tarefa = buscar_tarefa(idtarefa)
    if tarefa is None:
        flash("Tarefa não encontrada.")
        return redirect("/")
    if request.method == "GET":
        return render_template("confirmar_exclusao.html", tarefa=tarefa)
    apagar_tarefa(idtarefa)
    flash("Tarefa excluída.")
    return redirect("/")

@app.route("/editar/<int:idtarefa>", methods=["GET", "POST"])
def editar(idtarefa):
    tarefa = buscar_tarefa(idtarefa)
    if tarefa is None:
        flash("Tarefa não encontrada.")
        return redirect("/")

    if request.method == "GET":
        return render_template("formulario.html", categorias=CATEGORIAS, dados=tarefa, erros=[])

    nome_tarefa = request.form.get("nome_tarefa", "").strip()
    nome_tarefa = nome_tarefa or tarefa["nome_tarefa"]
    descricao = request.form.get("descricao", "").strip()
    categoria = request.form.get("categoria", "").strip()
    prazo_atual = tarefa["data_prazo"].isoformat()
    data_prazo = request.form.get("data_prazo", "") or prazo_atual
    prioridade = request.form.get("prioridade", "")

    erros = validar_tarefa(nome_tarefa, descricao, categoria, data_prazo, prioridade, prazo_atual)
    if erros:
        return render_template("formulario.html", categorias=CATEGORIAS, dados=request.form, erros=erros)
    
    if alterar_tarefa(idtarefa, nome_tarefa, descricao, categoria, data_prazo, prioridade):
        flash("Tarefa atualizada.")
    else:
        flash("Não foi possível atualizar a tarefa.")
    return redirect("/")

@app.route("/logout")
def logout():
    session.clear()
    flash("Você saiu do sistema.")
    return redirect("/login")

@app.before_request
def proteger_rotas():
    publicas = ("login", "static")
    if request.endpoint not in publicas and not session.get("login"):
        return redirect("/login")
       

if __name__ == "__main__":
    app.run(debug=True, port=5000) # DEBUG NOS AJUDA A ENCONTRAR ERROS, CASO ESTEJA DESLIGADO, ELE MASCARA OS ERROS MAS NÃO SIGNIFICA QUE O SISTEMA FUNCIONE PERFEITAMENTE
    # host='0.0.0.0' habilita IP público 