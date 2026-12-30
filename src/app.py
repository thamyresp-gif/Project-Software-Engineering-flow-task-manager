
from flask import Flask

from src.tarefas import criar_tarefa, listar_tarefas

app = Flask(__name__)

criar_tarefa("Estudar Flask")


@app.route("/")
def inicio():
    return "TechnFlow Task Maneger"


@app.route("/tarefas")
def ver_tarefas ():
    return listar_tarefas()