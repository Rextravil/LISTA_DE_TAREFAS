"""LISTA DE TAREFAS — 2.0.0"""

import json
import os
from datetime import date

ARQUIVO = "tarefas.json"
CATEGORIAS = ["Estudos", "Trabalho", "Pessoal", "Saúde", "Casa", "Outros"]
SEP = "─" * 55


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
#  VALIDAÇÃO
# ─────────────────────────────────────────

def validar_descricao(texto):
    texto = texto.strip()
    if not texto:
        raise ValueError("A descrição não pode ser vazia.")
    if len(texto) > 100:
        raise ValueError("A descrição deve ter no máximo 100 caracteres.")
    return texto


# ─────────────────────────────────────────
#  HELPERS
# ─────────────────────────────────────────

def buscar_por_id(tarefas, id_buscado):
    """Retorna a tarefa com o ID buscado, ou None se não encontrar."""
    for tarefa in tarefas:
        if tarefa["id"] == id_buscado:
            return tarefa
    return None


def proximo_id(tarefas):
    """Gera o próximo ID sequencial."""
    if not tarefas:
        return 1
    return max(t["id"] for t in tarefas) + 1


def linha_tarefa(t):
    """Formata uma tarefa como linha de texto para exibição."""
    status = "✅" if t["feita"] else "⬜"
    riscado = f"\033[9m{t['descricao']}\033[0m" if t["feita"] else t["descricao"]
    return f"  [{t['id']:<2}] {status} {t['prazo']}  {t['categoria']:<10}  {riscado}"


def escolher_categoria():
    """Exibe as categorias e retorna a escolhida."""
    print("\n  Categorias:")
    for i, cat in enumerate(CATEGORIAS, 1):
        print(f"    {i}. {cat}")
    while True:
        try:
            idx = int(input("  Escolha o número: ")) - 1
            if 0 <= idx < len(CATEGORIAS):
                return CATEGORIAS[idx]
        except ValueError:
            pass
        print("  Opção inválida, tente novamente.")


def pedir_id(mensagem, tarefas):
    """Pede um ID ao usuário e retorna a tarefa encontrada (ou None)."""
    try:
        id_digitado = int(input(mensagem))
    except ValueError:
        print("  ID inválido.")
        return None
    if id_digitado == 0:
        return None
    tarefa = buscar_por_id(tarefas, id_digitado)
    if not tarefa:
        print(f"  ID {id_digitado} não encontrado.")
    return tarefa


# ─────────────────────────────────────────
#  AÇÕES
# ─────────────────────────────────────────

def adicionar(tarefas):
    print("\n── NOVA TAREFA ──")

    while True:
        try:
            descricao = validar_descricao(input("\n  Descrição: "))
            break
        except ValueError as e:
            print(f"  ⚠  {e}")

    categoria = escolher_categoria()
    prazo = input(f"\n  Prazo [Enter = hoje ({date.today()})]: ").strip() or str(date.today())

    tarefas.append({
        "id": proximo_id(tarefas),
        "descricao": descricao,
        "categoria": categoria,
        "prazo": prazo,
        "feita": False,
    })
    salvar(tarefas)
    print(f"\n  ✅  Tarefa #{tarefas[-1]['id']} adicionada!")


def listar(tarefas):
    print("\n── TAREFAS ──")
    if not tarefas:
        print("\n  Nenhuma tarefa registrada.")
        return

    pendentes  = sorted([t for t in tarefas if not t["feita"]], key=lambda x: x["prazo"])
    concluidas = sorted([t for t in tarefas if t["feita"]],     key=lambda x: x["prazo"])

    if pendentes:
        print(f"\n  Pendentes ({len(pendentes)}):")
        for t in pendentes:
            print(linha_tarefa(t))

    if concluidas:
        print(f"\n  Concluídas ({len(concluidas)}):")
        for t in concluidas:
            print(linha_tarefa(t))

    print(f"\n  {SEP}")
    print(f"  Total: {len(tarefas)}  |  Pendentes: {len(pendentes)}  |  Concluídas: {len(concluidas)}")


def concluir(tarefas):
    listar(tarefas)
    pendentes = [t for t in tarefas if not t["feita"]]
    if not pendentes:
        return

    tarefa = pedir_id("\n  ID para concluir (0 = cancelar): ", tarefas)
    if tarefa:
        tarefa["feita"] = True
        salvar(tarefas)
        print(f"  ✅  '{tarefa['descricao']}' concluída!")


def editar(tarefas):
    """NOVO: permite editar a descrição de uma tarefa existente."""
    listar(tarefas)
    if not tarefas:
        return

    tarefa = pedir_id("\n  ID para editar (0 = cancelar): ", tarefas)
    if not tarefa:
        return

    print(f"  Descrição atual: {tarefa['descricao']}")
    while True:
        try:
            nova = validar_descricao(input("  Nova descrição: "))
            break
        except ValueError as e:
            print(f"  ⚠  {e}")

    tarefa["descricao"] = nova
    salvar(tarefas)
    print("  ✅  Tarefa atualizada!")


def remover(tarefas):
    listar(tarefas)
    if not tarefas:
        return

    tarefa = pedir_id("\n  ID para remover (0 = cancelar): ", tarefas)
    if tarefa:
        tarefas.remove(tarefa)
        salvar(tarefas)
        print(f"  ✅  '{tarefa['descricao']}' removida!")


# ─────────────────────────────────────────
#  MENU PRINCIPAL
# ─────────────────────────────────────────

def menu():
    tarefas = carregar()

    while True:
        print(f"\n  {SEP}")
        print(f"  📝  LISTA DE TAREFAS 2.0.0")
        print(f"  {SEP}")
        print("  1 · Adicionar   2 · Listar   3 · Concluir")
        print("  4 · Editar      5 · Remover  0 · Sair")

        opcao = input("\n  Opção: ").strip()

        if opcao == "1":
            adicionar(tarefas)
        elif opcao == "2":
            listar(tarefas)
        elif opcao == "3":
            concluir(tarefas)
        elif opcao == "4":
            editar(tarefas)
        elif opcao == "5":
            remover(tarefas)
        elif opcao == "0":
            print("\n  Até logo!\n")
            break
        else:
            print("  Opção inválida.")


if __name__ == "__main__":
    menu()
