
import pytest

from src.tarefas import concluir_tarefa, criar_tarefa, editar_tarefa, excluir_tarefa, listar_tarefas, tarefas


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


def test_editar_tarefa_muda_o_titulo():
    tarefas.clear()
    tarefa = criar_tarefa("Estudar", "Capítulo 1")

    editar_tarefa(tarefa["id"], titulo="Revisar")

    assert tarefa["titulo"] == "Revisar"
    assert tarefa["descricao"] == "Capítulo 1"


def test_editar_tarefa_inexistente_gera_erro():
    tarefas.clear()

    with pytest.raises(ValueError):
        editar_tarefa(99, titulo="Nada")


def test_concluir_tarefa_muda_status_para_done():
    tarefas.clear()
    tarefa = criar_tarefa("Estudar")

    concluir_tarefa(tarefa["id"])

    assert tarefa["status"] == "Done"


def test_excluir_tarefa_remove_da_lista():
    tarefas.clear()
    tarefa = criar_tarefa("Estudar")

    excluir_tarefa(tarefa["id"])

    assert listar_tarefas() == []


def test_excluir_tarefa_inexistente_gera_erro():
    tarefas.clear()

    with pytest.raises(ValueError):
        excluir_tarefa(99)


def test_criar_tarefa_apos_excluir_nao_repete_id():
    tarefas.clear()
    primeira = criar_tarefa("Estudar")
    segunda = criar_tarefa("Revisar")

    excluir_tarefa(primeira["id"])
    terceira = criar_tarefa("Entregar")

    assert terceira["id"] != segunda["id"]
