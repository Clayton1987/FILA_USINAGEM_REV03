# Fila de Usinagem (rev. 3)

Revisão 3 (mais recente) da fila de usinagem: status por fila e por peça, tela do operador para atualizar status, importação de planilha Excel com pandas, filtros e código de barras.

| | |
|---|---|
| **Tecnologias** | Django 5, pandas, openpyxl, django-filter, python-barcode |
| **Pasta local** | `C:\PYTHON_PROJS\FILA_USINAGEM_REV03` |
| **Repositório** | `FILA_USINAGEM_REV03` |

## Como executar (Windows)

```powershell
cd "C:\PYTHON_PROJS\FILA_USINAGEM_REV03"
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
cd machining_queue
python manage.py migrate
python manage.py createsuperuser   # opcional
python manage.py runserver
```

Depois acesse http://127.0.0.1:8000/

## Estrutura

```
machining_queue/
    machining_queue/
    media/
    usinagem/
    .gitignore
    db.sqlite3
    manage.py
.gitignore
README.md
requirements.txt
requiriments.txt
```

## O que fica fora do GitHub

Definido no `.gitignore`: vídeos e músicas, cache, ambientes virtuais (`.venv`) e arquivos `.env` com senhas. Esses arquivos continuam apenas no computador. Planilhas, CSV, XML, PDF, TXT, bancos `db.sqlite3`, executáveis e `.rar` **vão** para o repositório.

---
*Documentação gerada em 06/12/2026.*
