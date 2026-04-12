"""LISTA DE TAREFAS"""

import json
import os
from datetime import date

ARQUIVO = "tarefas.json"


# ─────────────────────────────────────────
#  SALVAR E CARREGAR
# ─────────────────────────────────────────

def carregar():
    if not os.path.exists(ARQUIVO):
        return []

    with open(ARQUIVO, "r", encoding="utf-8") as f:
        return json.load(f)


def salvar(tarefas):
    with open(ARQUIVO, "w", encoding="utf-8") as f:
        json.dump(tarefas, f, ensure_ascii=False, indent=2)


# ─────────────────────────────────────────
#  AÇÕES
# ─────────────────────────────────────────

def adicionar(tarefas):
    print("\n── NOVA TAREFA ──")

    descricao = input("Descrição: ").strip()
    if not descricao:
        print("Descrição não pode ser vazia!")
        return

    categoria = input("Categoria (ex: Estudos, Trabalho, Pessoal): ").strip()
    if not categoria:
        categoria = "Geral"

    prazo = input(f"Prazo (Enter = hoje {date.today()}): ").strip()
    if not prazo:
        prazo = str(date.today())

    # Gera um ID único: pega o maior ID existente e soma 1
    if tarefas:
        novo_id = max(t["id"] for t in tarefas) + 1
    else:
        novo_id = 1

    nova_tarefa = {
        "id": novo_id,
        "descricao": descricao,
        "categoria": categoria,
        "prazo": prazo,
        "feita": False,
    }

    tarefas.append(nova_tarefa)
    salvar(tarefas)
    print(f"Tarefa #{novo_id} adicionada!")


def listar(tarefas):
    print("\n── TAREFAS ──")

    if not tarefas:
        print("Nenhuma tarefa ainda.")
        return

    for t in tarefas:
        status = "✅" if t["feita"] else "⬜"
        print(f"[{t['id']}] {status} {t['prazo']} | {t['categoria']} | {t['descricao']}")


def concluir(tarefas):
    listar(tarefas)

    try:
        id_escolhido = int(input("\nID da tarefa concluída (0 = cancelar): "))
    except ValueError:
        print("ID inválido.")
        return

    if id_escolhido == 0:
        return

    for tarefa in tarefas:
        if tarefa["id"] == id_escolhido:
            tarefa["feita"] = True
            salvar(tarefas)
            print("Tarefa marcada como concluída!")
            return

    print("ID não encontrado.")


def remover(tarefas):
    listar(tarefas)

    try:
        id_escolhido = int(input("\nID da tarefa a remover (0 = cancelar): "))
    except ValueError:
        print("ID inválido.")
        return

    if id_escolhido == 0:
        return

    # Filtra todas as tarefas EXCETO a que queremos remover
    tarefas_novas = [t for t in tarefas if t["id"] != id_escolhido]

    if len(tarefas_novas) == len(tarefas):
        print("ID não encontrado.")
        return

    tarefas.clear()
    tarefas.extend(tarefas_novas)
    salvar(tarefas)
    print("Tarefa removida!")


# ─────────────────────────────────────────
#  MENU PRINCIPAL
# ─────────────────────────────────────────

def menu():
    tarefas = carregar()

    while True:
        print("\n══════════════════════")
        print("   LISTA DE TAREFAS   ")
        print("══════════════════════")
        print("1 - Adicionar tarefa")
        print("2 - Listar tarefas")
        print("3 - Marcar como concluída")
        print("4 - Remover tarefa")
        print("0 - Sair")

        opcao = input("\nEscolha: ").strip()

        if opcao == "1":
            adicionar(tarefas)
        elif opcao == "2":
            listar(tarefas)
        elif opcao == "3":
            concluir(tarefas)
        elif opcao == "4":
            remover(tarefas)
        elif opcao == "0":
            print("Até logo!")
            break
        else:
            print("Opção inválida, tente novamente.")


if __name__ == "__main__":
    menu()
