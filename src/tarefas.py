
tarefas = []


def criar_tarefa(titulo, descricao=""):
    """Cria uma tarefa e a adiciona à lista."""

#Tem que ter um titulo
    if not titulo.strip():
        raise ValueError("O titulo é obrigatório!")



# montar um dicionário
    tarefa = {
     "id": len(tarefas) +1,
     "titulo": titulo,
     "descricao": descricao,
     "status": "To Do"
}


    tarefas.append(tarefa)
    
    return(tarefa)

