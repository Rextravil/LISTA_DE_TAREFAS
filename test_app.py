"""Testes para o LISTA DE TAREFAS """

import sys
import os
import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from app import validar_descricao, adicionar, concluir, remover, carregar, salvar


@pytest.fixture
def tarefas(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    return []


# ── Validação ─────────────────────────────────────────────

def test_descricao_vazia():
    with pytest.raises(ValueError, match="vazia"):
        validar_descricao("   ")


def test_descricao_muito_longa():
    with pytest.raises(ValueError, match="100"):
        validar_descricao("x" * 101)


def test_descricao_valida():
    assert validar_descricao("  Estudar Python  ") == "Estudar Python"


# ── CRUD ──────────────────────────────────────────────────

def test_adicionar_tarefa(tarefas, tmp_path, monkeypatch):
    entradas = iter(["Ler livro", "1", "2024-07-01"])
    monkeypatch.setattr("builtins.input", lambda _="": next(entradas))
    monkeypatch.chdir(tmp_path)
    adicionar(tarefas)
    assert len(tarefas) == 1
    assert tarefas[0]["descricao"] == "Ler livro"
    assert tarefas[0]["feita"] is False


def test_concluir_tarefa(tarefas, tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    tarefas.append({"id": 1, "descricao": "Tarefa X", "categoria": "Estudos",
                    "prazo": "2024-07-01", "feita": False})
    monkeypatch.setattr("builtins.input", lambda _="": "1")
    concluir(tarefas)
    assert tarefas[0]["feita"] is True


def test_remover_tarefa(tarefas, tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    tarefas.append({"id": 1, "descricao": "Remover", "categoria": "Outros",
                    "prazo": "2024-07-01", "feita": False})
    monkeypatch.setattr("builtins.input", lambda _="": "1")
    remover(tarefas)
    assert len(tarefas) == 0


def test_persistencia(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    dados = [{"id": 1, "descricao": "Persistir", "categoria": "Estudos",
              "prazo": "2024-07-01", "feita": False}]
    salvar(dados)
    assert carregar() == dados
