# Task 001: Tela de Login

## Descrição
Criar a tela inicial de login com validação de credenciais e armazenamento seguro do token.

## Subtarefas

### 1.1 Estrutura HTML
- [x] Criar formulário de login com campos: email, senha
- [x] Adicionar botão de submit
- [x] Adicionar link para "esqueci minha senha"
- [x] Adicionar link para "cadastrar"

### 1.2 Estilização CSS
- [x] Estilizar campos de input com focus states
- [x] Estilizar botão de submit com hover/active
- [x] Criar layout responsivo (mobile first)
- [x] Adicionar loading state durante autenticação

### 1.3 Validação Frontend
- [x] Validar formato de email
- [x] Validar senha mínima (6 caracteres)
- [x] Exibir mensagens de erro inline

### 1.4 Integração Backend
- [x] Criar endpoint de autenticação `/api/auth/login`
- [x] Implementar retorno de token JWT
- [x] Tratar erros de autenticação (401, 500)

### 1.5 Armazenamento Seguro do Token
- [x] Utilizar localStorage para armazenar token (simplificado para demo)
- [x] Implementar mecanismo de redirecionamento
- [x] Configurar logout

---

## Referências
- [MDN - Form Validation](https://developer.mozilla.org/pt-BR/docs/Web/HTML/Constraint_validation)
- [OWASP - Storage](https://cheatsheetseries.owasp.org/cheatsheets/HTML5_Security_Cheat_Sheet.html#local-storage)

## Status
- [ ] Pendente
- [ ] Em Andamento
- [x] Concluído