
import pytest

from src.tarefas import criar_tarefa, listar_tarefas, tarefas


def test_criar_tarefa_comeca_em_to_do():
    tarefa = criar_tarefa("Estudar Python")

    assert tarefa["status"] == "To Do"


def test_criar_tarefa_sem_titulo_gera_erro():
    with pytest.raises(ValueError):
        criar_tarefa("   ")


def test_listar_tarefas_sem_filtro_retorna_todas():
    tarefas.clear()
    criar_tarefa("Estudar")
    criar_tarefa("Entregar trabalho")

    assert len(listar_tarefas()) == 2


def test_listar_tarefas_filtra_por_status():
    tarefas.clear()
    criar_tarefa("Estudar")
    concluida = criar_tarefa("Entregar trabalho")
    concluida["status"] = "Done"

    assert listar_tarefas("Done") == [concluida]
