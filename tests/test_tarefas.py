
import pytest

from src.tarefas import criar_tarefa

def test_criar_tarefa_comeca_em_to_do():
    tarefa = criar_tarefa("Estudar Python")

    assert tarefa["status"] == "To Do"

def test_criar_tarefa_sem_titulo_gera_erro():
    with pytest.raises(ValueError):
        criar_tarefa("   ")