# Plataforma Delivery — MySQL no Render

Esta versão utiliza **MySQL 8.4**, FastAPI e React/Vite. Não utiliza SQLite nem PostgreSQL.

## Publicação pelo Blueprint

1. Envie o CONTEÚDO desta pasta `delivery_mvp` para a raiz de um repositório GitHub.
   O arquivo `render.yaml` precisa ficar na raiz do repositório.
2. No Render, escolha **New + > Blueprint** e conecte esse repositório.
3. O Blueprint cria três serviços na região Oregon: `delivery-mysql` (privado),
   `delivery-api` e `delivery-frontend`.
4. Quando o Render solicitar `MYSQL_PASSWORD` e `MYSQL_ROOT_PASSWORD`, informe
   senhas fortes. No serviço `delivery-api`, informe em `MYSQL_PASSWORD`
   exatamente a mesma senha definida para `MYSQL_PASSWORD` no MySQL.
5. No serviço `delivery-frontend`, defina `VITE_API_URL` com a URL pública
   do serviço `delivery-api`, por exemplo `https://delivery-api.onrender.com`.
6. No serviço `delivery-api`, atualize `CORS_ORIGINS` para a URL pública do
   frontend, por exemplo `https://delivery-frontend.onrender.com`, e faça redeploy.

## Configuração e persistência do MySQL

O serviço `delivery-mysql` é privado e não fica exposto à internet pública.
O backend conecta pelo hostname privado `delivery-mysql` na porta `3306`.
O disco persistente é montado em `/var/lib/mysql`, local de dados da imagem oficial.
Não remova o disco para evitar perda dos dados.

O serviço MySQL e o disco persistente são pagos no Render. O Blueprint usa
`starter` para o serviço privado e 10 GB de disco; confirme os preços atuais
antes de criar os recursos.

## Importante sobre seus dados locais

O MySQL instalado no Ubuntu não é copiado automaticamente para o Render.
Para migrar dados existentes, faça backup com `mysqldump` e restaure no MySQL
do Render depois que ele estiver ativo. Não exponha a porta 3306 publicamente.

## Testes

- API: `https://SUA-API.onrender.com/health`
- Documentação: `https://SUA-API.onrender.com/docs`

## Execução local com Docker

Na pasta do projeto:
`docker compose up --build`

O Compose usa MySQL local em Docker para desenvolvimento. Não execute
`docker compose down -v` se quiser preservar o volume local `mysql_data`.

Nunca envie senhas reais ao GitHub. Não reutilize as senhas de exemplo.
