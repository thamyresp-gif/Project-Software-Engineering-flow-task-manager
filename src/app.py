
from flask import Flask, redirect, render_template, request

from src.tarefas import criar_tarefa, listar_tarefas

app = Flask(__name__)

criar_tarefa("Estudar Flask")


@app.route("/")
def inicio():
    return render_template("index.html", tarefas=listar_tarefas())


@app.route("/tarefas")
def ver_tarefas ():
    return listar_tarefas()


@app.route("/criar", methods=["POST"])
def criar():
    titulo = request.form["titulo"]
    criar_tarefa(titulo)
    return redirect("/")