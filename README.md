# Plataforma de Delivery — MVP inicial

Protótipo acadêmico construído a partir da documentação AV2. Inclui cadastro/login por perfil, catálogo de restaurantes e produtos, criação de pedidos, pagamento simulado, painel do restaurante e fluxo básico do entregador.

## Requisitos
- Docker Engine e Docker Compose plugin instalados.
- Navegador atualizado.

## Iniciar no Linux
1. Extraia o ZIP e abra um terminal dentro da pasta `delivery_mvp`.
2. Execute: `docker compose up --build`
3. Aguarde o PostgreSQL ficar saudável e a API iniciar.
4. Abra `http://localhost:5173`.
5. Documentação interativa da API: `http://localhost:8000/docs`.

Para parar: `Ctrl+C`; depois `docker compose down`.
Para apagar também os dados locais: `docker compose down -v` (ATENÇÃO: remove os dados do banco).

## Teste rápido
1. Cadastre um usuário com perfil **Restaurante**.
2. Saia e cadastre um usuário com perfil **Cliente**.
3. Entre como Restaurante e cadastre um produto.
4. Entre como Cliente, selecione o restaurante, abra o cardápio e faça um pedido.
5. Use o botão **Pagar (teste)**. Isso apenas simula a aprovação; não cobra dinheiro.
6. Entre novamente como Restaurante e altere o pedido para **Preparando** e depois **Pronto**.
7. Cadastre um usuário como **Entregador**, entre com ele e aceite a entrega; finalize pelo painel.

## Serviços incluídos no ambiente local
- API FastAPI: `http://localhost:8000`
- PostgreSQL: porta `5432`
- RabbitMQ Management: `http://localhost:15672` (usuário/senha padrão: `guest` / `guest`)
- Redis: porta `6379`
- Frontend React/Vite: `http://localhost:5173`

## Limites desta versão
Este é um MVP executável para validar os fluxos centrais. A API está organizada por módulos de domínio em um único processo, ainda não é a decomposição final em microsserviços independentes prevista no documento. RabbitMQ e Redis já estão disponíveis no ambiente, mas os consumidores/eventos e cache ainda não foram ligados. Pagamento é simulado; não há integração financeira real, push/SMS/e-mail, geolocalização, aplicativo Flutter, Kubernetes, NGINX Gateway, observabilidade completa, testes de carga ou garantia de 99,9%. Antes de produção, implementar migrações (Alembic), testes, rate limiting, HTTPS, segredos seguros, idempotência persistente e separar serviços/bancos conforme Database-per-Service.
