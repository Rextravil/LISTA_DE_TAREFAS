

## Estrutura

```
Lista_De_tarefas 1.0.0
├── app.py         
├── test_app.py      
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

- Adicionar tarefa (descrição, categoria, prazo)
- Listar tarefas (pendentes e concluídas separadas)
- Marcar tarefa como concluída
- Remover tarefa por ID
-
- Dados salvos em `tarefas.json`

## Versão

1.0.0
