# 📝 To-Do List / Estudos

Aplicação CLI simples para gerenciar tarefas e estudos no terminal.

## Estrutura

```
todo_simples/
├── app.py           # Toda a aplicação
├── test_app.py      # Testes com pytest
├── requirements.txt
└── README.md
```

## Instalação

```bash
pip install -r requirements.txt
```

## Uso

```bash
python app.py
```

## Testes

```bash
pytest test_app.py -v
```

## Lint

```bash
ruff check app.py test_app.py
```

## Funcionalidades

- ➕ Adicionar tarefa (descrição, categoria, prazo)
- 📋 Listar tarefas (pendentes e concluídas separadas)
- ✅ Marcar tarefa como concluída
- 🗑️ Remover tarefa por ID
- 💾 Dados salvos em `tarefas.json`

## Versão

1.0.0
