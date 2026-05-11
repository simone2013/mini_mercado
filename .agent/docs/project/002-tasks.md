# Tasks Iniciais - Mini Mercado

Lista de atividades para a fase inicial do projeto, seguindo a estrutura de desenvolvimento modular.

## [MM-001] Setup do Ambiente Backend (Python)
- [x] Criar ambiente virtual e instalar dependências (`fastapi`, `uvicorn`, `sqlalchemy`, `mysql-connector-python`, `python-jose`, `passlib`).
- [x] Configurar conexão com MySQL via SQLAlchemy.
- [x] Criar modelos de `User` e `Product`.

## [MM-002] Autenticação e Token de Segurança (FastAPI)
- [x] Implementar schemas de Pydantic para validação.
- [x] Implementar rotas de Registro, Login e Alteração de Senha.
- [x] Criar utilitários de segurança (hash de senha e criação de JWT).
- [x] Implementar dependência de autenticação para rotas protegidas.

## [MM-003] Frontend: Tela de Login e Cadastro
- [x] Criar `login.html` com design premium (Aesthetics focus).
- [x] Implementar formulário de login e cadastro alternável.
- [x] Adicionar máscaras de Telefone e CEP no formulário de cadastro.
- [x] Consumir API de autenticação.

## [MM-004] CRUD de Clientes (Banco de Dados)
- [x] Criar interface para listar clientes.
- [x] Implementar modais para Adicionar/Editar/Excluir.
- [x] Validar campos obrigatórios e formato de CEP/Telefone.

## [MM-005] CRUD de Produtos e Notificações (WebSocket)
- [x] Criar interface de gerenciamento de estoque.
- [x] Implementar lógica de entrada e saída de mercadorias.
- [x] Configurar servidor WebSocket para emitir alertas.
- [x] Adicionar listener no frontend para exibir avisos de estoque zerado.
