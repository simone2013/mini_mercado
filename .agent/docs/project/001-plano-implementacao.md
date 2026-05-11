# Plano de Implementação - Sistema de Mini Mercado

Este documento detalha a arquitetura e as etapas de desenvolvimento do sistema de Mini Mercado, focado em gestão de clientes e controle de estoque em tempo real.

## 1. Visão Geral
O sistema permitirá o cadastro de clientes, autenticação segura para administradores e clientes, e um controle rigoroso de estoque com notificações via WebSocket quando itens atingirem nível zero.

## 2. Tecnologias Utilizadas
- **Backend**: Python com FastAPI.
- **Banco de Dados**: MySQL (SQLAlchemy / SQLModel).
- **Autenticação**: JWT (PyJWT / Passlib).
- **Tempo Real**: WebSockets (FastAPI).
- **Frontend**: HTML5, CSS3 (Vanilla) e JavaScript (ES6+).

## 3. Estrutura de Banco de Dados (MySQL)

### Tabela `usuarios` (Administradores e Clientes)
- `id`: INT (PK, AI)
- `nome`: VARCHAR(255)
- `email`: VARCHAR(255) (Unique)
- `senha`: VARCHAR(255) (Hashed)
- `tipo`: ENUM('admin', 'cliente')
- `telefone`: VARCHAR(20) (Mascara: (XX) XXXXX-XXXX)
- `cep`: VARCHAR(9) (Mascara: XXXXX-XXX)
- `rua`: VARCHAR(255)
- `numero`: VARCHAR(20)
- `bairro`: VARCHAR(100)

### Tabela `produtos`
- `id`: INT (PK, AI)
- `nome`: VARCHAR(255)
- `marca`: VARCHAR(100)
- `preco`: DECIMAL(10,2)
- `estoque_atual`: INT
- `estoque_minimo`: INT (Default: 0)

## 4. Funcionalidades Principais

### Fase 1: Autenticação e Gestão de Usuários
- [ ] Tela de Login elegante e responsiva.
- [ ] Cadastro de usuários (Admin pode cadastrar outros admins; Clientes podem se auto-cadastrar).
- [ ] Recuperação/Alteração de senha.
- [ ] Middleware de proteção de rotas via Token JWT.

### Fase 2: CRUD de Clientes (Painel Admin)
- [ ] Listagem de clientes com busca.
- [ ] Cadastro, edição e exclusão.
- [ ] Máscaras de input para CEP e Telefone.

### Fase 3: Gestão de Estoque (Painel Admin)
- [ ] Cadastro de mercadorias.
- [ ] Registro de entradas e saídas.
- [ ] Alertas em tempo real via WebSocket quando o estoque zerar.

## 5. Próximos Passos (Tasks)
1. Configuração do ambiente Node.js e MySQL.
2. Desenvolvimento da API de Autenticação.
3. Criação da UI de Login e Dashboard.
4. Implementação do CRUD de Clientes.
5. Implementação do CRUD de Produtos e Lógica de WebSocket.
