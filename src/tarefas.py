

tarefas = []


def criar_tarefa(titulo, descricao=""):
    """Cria uma tarefa e a adiciona à lista."""

#Tem que ter um titulo
    if not titulo.strip():
        raise ValueError("O titulo é obrigatório!")

    maior_id = 0

    for tarefa in tarefas:
        if tarefa["id"] > maior_id:
            maior_id = tarefa["id"]



# montar um dicionário
    tarefa = {
     "id": len(tarefas) +1,
     "titulo": titulo,
     "descricao": descricao,
     "status": "To Do"
}

    tarefas.append(tarefa)
    
    return tarefa


def listar_tarefas(status=None):
    """Retornar todas as tarefas ou só as de um status."""

    if status is None:
        return tarefas

    filtradas = []

    for tarefa in tarefas:
        if tarefa["status"] == status:
            filtradas.append(tarefa)

    return filtradas 


def editar_tarefa(id_tarefa, titulo=None, descricao=None):
    """Altera o titulo e/ou a descrição de uma tarefa."""

    for tarefa in tarefas:                  
        if tarefa["id"] == id_tarefa:       

            if titulo is not None:
                tarefa["titulo"] = titulo

            if descricao is not None:
                tarefa["descricao"] = descricao

            return tarefa

    raise ValueError("Tarefa não encontrada!")

  
def concluir_tarefa(id_tarefa):
    """Marca uma tarefa como concluída."""

    for tarefa in tarefas:
        if tarefa["id"] == id_tarefa:
            tarefa["status"] = "Done"

            return tarefa
        
    raise ValueError("Tarefa não encontrada!")


def excluir_tarefa(id_tarefa):
    """Remove uma tarefa da lista."""

    for tarefa in tarefas:
        if tarefa["id"] == id_tarefa:

            tarefas.remove(tarefa)

            return tarefa

    raise ValueError("Tarefa não encontrada")        


