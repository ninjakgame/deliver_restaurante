# Plataforma de Delivery — versão corrigida para MySQL e Render

Esta versão usa **MySQL** (não usa SQLite nem PostgreSQL). O backend é FastAPI e o frontend é React/Vite.

## Publicar no Render

O projeto deve estar no GitHub mantendo esta estrutura:
`delivery_mvp/backend` e `delivery_mvp/frontend`.

### 1. Banco MySQL
O Render não oferece MySQL gerenciado nativamente. Crie/tenha um MySQL em um provedor externo que aceite conexões remotas.
Crie um banco e um usuário próprios para a aplicação e autorize conexões do Render conforme as regras do provedor.
Não use `localhost` como host do banco remoto.

No Render, configure no serviço da API:
- `DATABASE_URL`: `mysql+pymysql://USUARIO:SENHA@HOST:3306/NOME_DO_BANCO`
- `SECRET_KEY`: uma chave longa, aleatória e privada.
- `CORS_ORIGINS`: URL pública do Static Site, por exemplo `https://seu-site.onrender.com`.

Se a senha tiver caracteres especiais (`@`, `:`, `/`, `#` etc.), faça URL-encoding antes de colocá-la na URL.

### 2. API (Web Service)
- Root Directory: `delivery_mvp/backend`
- Runtime: Python 3
- Build Command: `pip install -r requirements.txt`
- Start Command: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`

### 3. Frontend (Static Site)
- Root Directory: `delivery_mvp/frontend`
- Build Command: `npm install && npm run build`
- Publish Directory: `dist`
- Environment Variable: `VITE_API_URL` = URL pública da API, sem `/api/v1`.
  Exemplo: `https://sua-api.onrender.com`

Depois de publicar o frontend, copie a URL dele para `CORS_ORIGINS` na API e faça novo deploy da API.

### 4. Verificação
- API: abra `https://SUA-API.onrender.com/health` e espere `{"status":"ok","service":"delivery-api"}`.
- Documentação: `https://SUA-API.onrender.com/docs`.

## Executar localmente com Docker
Na pasta `delivery_mvp`, execute:
`docker compose up --build`
- Frontend: http://localhost:5173
- API: http://localhost:8000
- Documentação: http://localhost:8000/docs

Para encerrar: `docker compose down`.
Os dados do MySQL ficam no volume `mysql_data`. **Não use `docker compose down -v` se quiser preservar o banco.**

## Segurança e observações
- Altere as senhas de desenvolvimento do Docker antes de qualquer uso público.
- Nunca envie `.env` ou senhas ao GitHub.
- A aplicação cria as tabelas na inicialização; para evolução/produção, adote migrações Alembic.
- Pagamento continua sendo simulado; não há cobrança financeira real.
