# Livraria

Aplicação Django para consulta pública do acervo e gerenciamento restrito a administradores.

Código-fonte: [jpmenezesdev/Livraria](https://github.com/jpmenezesdev/Livraria).

## Desenvolvimento local

```powershell
.\.venv\Scripts\python.exe manage.py runserver
```

O ambiente local usa SQLite. No Render ou Vercel, a aplicação exige `DATABASE_URL` apontando para PostgreSQL e `DJANGO_SECRET_KEY` definido como variável secreta. `DJANGO_DEBUG` deve ficar `False` em produção.

## Dados iniciais

`livraria/fixtures/catalogo_inicial.json` contém somente os livros do catálogo local. O banco de usuários e as credenciais locais não são exportados. O build aplica migrações e importa o catálogo de demonstração somente quando o banco ainda não tem livros.

## Deploy

- Vercel reconhece o projeto Django pelo `manage.py`; `pyproject.toml` define o build de migrações, arquivos estáticos e dados iniciais.
- `render.yaml` configura Web Service e PostgreSQL no Render. Os planos nele configurados são pagos; revise o custo mostrado pelo Render antes de aplicar o Blueprint.

Depois de criar a aplicação e o banco, crie a conta administradora de produção separadamente. Usuários e senhas do banco local não são transferidos.
