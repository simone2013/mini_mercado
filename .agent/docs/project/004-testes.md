# Plano de Testes - Backend Python (FastAPI)

Este guia explica como testar a nova implementação do backend em Python.

## 1. Verificação de Dependências
- **Comando**: `pip list`
- **O que checar**: `fastapi`, `uvicorn`, `sqlalchemy`, `mysql-connector-python`.

## 2. Inicialização do Servidor
- **Comando**: `python main.py` (ou `uvicorn main:app --reload --port 3000`)
- **Resultado Esperado**: Mensagem informando que o Uvicorn está rodando em `http://0.0.0.0:3000`.

## 3. Teste da Documentação Automática (Swagger)
Uma vantagem do FastAPI é a documentação automática.
- **Ação**: Com o servidor rodando, acesse `http://localhost:3000/docs` no navegador.
- **O que testar**: Você pode testar todos os endpoints (Register, Login) diretamente pelo navegador.

## 4. Variáveis de Ambiente
O arquivo `.env` continua sendo usado para configurar a conexão com o MySQL.

## 5. Teste de Interface (Frontend)
Para validar o visual e o comportamento da tela de login:

### 5.1 Visual e UX
- **Ação**: Abra o arquivo `frontend/login.html` no seu navegador.
- **O que observar**: 
  - O fundo deve ter um gradiente suave com efeito de "cubos" sutis.
  - O formulário deve ter um efeito de vidro (blur).
  - Ao passar o mouse nos campos de texto, eles devem brilhar levemente.

### 5.2 Funcionalidades
- **Troca de Form**: Clique em "Cadastre-se" e veja se o formulário de cadastro aparece suavemente.
- **Máscaras**: Digite no campo de Telefone e CEP. Eles devem formatar automaticamente enquanto você digita.
- **Fluxo Completo**:
  1. Com o backend rodando (`python main.py`), preencha o cadastro.
  2. Clique em "Criar Conta". Você deve ver um alerta de sucesso.
  3. Faça o login com os dados criados. O sistema deve exibir um alerta de boas-vindas com seu nome.

### 5.3 Verificação Técnica
- Abra o **Console do Desenvolvedor** (F12).
- Verifique se não há erros de `Mixed Content` ou `CORS`.
- Observe se a conexão WebSocket aparece como conectada na aba "Network > WS".

## 8. Gerenciamento de Clientes (CRUD)
Para testar a gestão de clientes:

### 8.1 Acesso Administrativo
- **Ação**: Faça login com uma conta do tipo `admin`.
- **Esperado**: Redirecionamento automático para `clients.html`.

### 8.2 Listagem
- **Ação**: Na tela de Clientes, observe a tabela.
- **Esperado**: Todos os usuários cadastrados como "Cliente" devem aparecer na lista com seus respectivos dados (Nome, Email, Telefone, Bairro).

### 8.3 Exclusão
- **Ação**: Clique no botão **Excluir** de um cliente.
- **Esperado**: 
  - Um alerta de confirmação deve aparecer.
  - Ao confirmar, o cliente deve sumir da lista e ser removido do banco de dados.

## 9. Gestão de Estoque e WebSockets
Para testar os alertas em tempo real:

### 9.1 Cadastro de Produto
- **Ação**: Na tela de **Produtos**, clique em "Novo Produto".
- **Ação**: Preencha o nome, marca, preço e estoque inicial (ex: 5).
- **Esperado**: O produto deve aparecer na lista.

### 9.2 Alerta de Estoque Zerado
- **Ação**: Localize o produto recém-criado.
- **Ação**: Clique no botão `-` repetidamente até que o estoque chegue a **0**.
- **Esperado**: 
  - Assim que o valor atingir 0, um alerta do navegador (`alert`) deve aparecer informando que o produto acabou.
  - Uma tag vermelha **"ZERADO"** deve aparecer ao lado da quantidade.
  - Se você tiver outra aba aberta no mesmo sistema, o alerta também deve disparar lá simultaneamente.

### 9.3 Entrada de Mercadoria
- **Ação**: Clique no botão `+`.
- **Esperado**: A quantidade deve subir e o alerta "ZERADO" deve sumir.