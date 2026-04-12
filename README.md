# Lista de Tarefas

---

## 📌 Descrição do Problema Real

Muitos estudantes e trabalhadores enfrentam dificuldades para organizar suas tarefas diárias, compromissos e rotinas de estudo. A falta de um sistema simples de acompanhamento leva à procrastinação, esquecimento de prazos e queda de produtividade. Esse problema afeta especialmente pessoas que não têm acesso ou familiaridade com ferramentas digitais complexas.

---

## 💡 Proposta de Solução

Uma aplicação de linha de comando (CLI) leve e intuitiva que permite registrar, acompanhar e gerenciar tarefas do dia a dia — sem necessidade de internet, cadastro ou configuração complexa. O usuário consegue adicionar tarefas, definir categoria e prazo, marcar como concluída, editar e remover, tudo pelo terminal.

---

## 👥 Público-alvo

- Estudantes que precisam organizar rotinas de estudo
- Profissionais que desejam controlar tarefas sem depender de apps externos
- Pessoas que preferem ferramentas simples, diretas e offline

---

## Funcionalidades

| Funcionalidade | Descrição |
|---|---|
| Adicionar tarefa | Registra descrição, categoria e prazo |
| Listar tarefas | Exibe pendentes e concluídas separadamente |
| Concluir tarefa | Marca uma tarefa como feita pelo ID |
| Editar tarefa | Atualiza a descrição de uma tarefa existente |
| Remover tarefa | Remove uma tarefa pelo ID |
| Persistência | Dados salvos automaticamente em `tarefas.json` |

---

## Tecnologias Utilizadas

| Tecnologia | Finalidade |
|---|---|
| Python 3.10+ | Linguagem principal |
| JSON (stdlib) | Persistência de dados |
| pytest | Testes automatizados |
| ruff | Linting e análise estática |
| GitHub Actions | Pipeline de CI |

---

## 📁 Estrutura do Projeto

```
todo-list/
├── app.py              # Toda a aplicação (CLI + lógica)
├── test_app.py         # Testes automatizados com pytest
├── requirements.txt    # Dependências do projeto
├── README.md           # Documentação
├── .gitignore
└── .github/
    └── workflows/
        └── ci.yml      # Pipeline de CI
```

---

## Instalação

### Pré-requisitos

- Python 3.10 ou superior
- pip

### Passos

```bash
# 1. Clone o repositório
git clone https://Rextravil@github.com/Rextravil/LISTA_DE_TAREFAS.git
cd Lista_De_tarefas 2.0.0

# 2. (Opcional) Crie um ambiente virtual
python -m venv .venv
.venv\Scripts\activate        # Windows

# 3. Instale as dependências
pip install -r requirements.txt
```

---

## ▶️ Execução

```bash
python app.py
```

Você verá o menu interativo:

```
  ───────────────────────────────────────────────────────
  📝  LISTA DE TAREFAS  v3
  ───────────────────────────────────────────────────────
  1 · Adicionar   2 · Listar   3 · Concluir
  4 · Editar      5 · Remover  0 · Sair
```

> Os dados são salvos automaticamente no arquivo `tarefas.json` na mesma pasta.

---

## 🧪 Como Rodar os Testes

```bash
pytest test_app.py -v
```

Saída esperada:

```
test_app.py::test_descricao_vazia          PASSED
test_app.py::test_descricao_muito_longa    PASSED
test_app.py::test_descricao_valida         PASSED
test_app.py::test_adicionar_tarefa         PASSED
test_app.py::test_concluir_tarefa          PASSED
test_app.py::test_remover_tarefa           PASSED
test_app.py::test_persistencia             PASSED
```

---

## 🔍 Como Rodar o Lint

```bash
ruff check app.py test_app.py
```

Para corrigir automaticamente o que for possível:

```bash
ruff check --fix app.py test_app.py
```

---

## 🔄 Pipeline CI (GitHub Actions)

A pipeline roda automaticamente em todo `push` e `pull_request`:

1. Setup do Python 3.12
2. Instalação das dependências
3. Lint com `ruff`
4. Testes com `pytest`

---

## 👤 Autor

Desenvolvido por Pedro Maia reis

- GitHub: [@Rextravil](https://github.com/Rextravil)

---
