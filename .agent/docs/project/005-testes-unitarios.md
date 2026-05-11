# Testes Unitários por Módulo

Este documento lista a cobertura de testes unitários aplicados no projeto, estruturados em conformidade com as regras modulares adotadas. O foco primário é garantir que todas as possibilidades de sucesso e de erro (exceções) tenham cobertura apropriada.

## Módulo: Autenticação (Backend)
**Arquivo:** `backend/tests/test_auth.py`

| Teste | Descrição do Cenário | Status |
|---|---|---|
| `test_login_success` | Verifica login com credenciais corretas, validando o retorno do token via JSON e cookies HttpOnly | ✔️ Concluído |
| `test_login_invalid_email` | Verifica tentativa de login com email inexistente no mock (gera HTTP 401) | ✔️ Concluído |
| `test_login_invalid_password` | Verifica tentativa de login com senha incorreta (gera HTTP 401) | ✔️ Concluído |
| `test_login_missing_fields` | Verifica validação da requisição ao omitir campos obrigatórios no OAuth2Form (gera HTTP 422) | ✔️ Concluído |
| `test_refresh_token_success` | Verifica renovação do access token ao fornecer um refresh token válido através do cookie correspondente | ✔️ Concluído |
| `test_refresh_token_missing` | Verifica chamada ao endpoint de refresh de tokens sem fornecimento do cookie `refresh_token` (HTTP 401) | ✔️ Concluído |
| `test_refresh_token_invalid` | Verifica tratamento de token malformado ou expirado ao decodificar com `python-jose` (HTTP 401) | ✔️ Concluído |
| `test_logout` | Verifica a expiração intencional dos cookies `access_token` e `refresh_token` utilizando a propriedade `Max-Age=0` no Response HTTP | ✔️ Concluído |

---

## Módulo: Validação e Eventos Frontend
**Arquivo:** `frontend/js/auth/events.js` e `app.js`

*Nota: Os testes front-end (com ferramentas como Jest/Vitest) serão implementados na próxima rodada da arquitetura de Testes.*

| Teste | Descrição do Cenário | Status |
|---|---|---|
| `validateForm_success` | Retorna verdadeiro ao preencher email válido e senha >= 6 caracteres | ⏳ Pendente |
| `validateForm_empty` | Bloqueia envio se e-mail ou senha estiverem vazios e lança erro inline | ⏳ Pendente |
| `isValidEmail_false` | Bloqueia formato incorreto usando regex global de verificação de emails | ⏳ Pendente |
| `storage_flags_set` | Verifica se `sessionStorage.setItem('gps_token', 'true')` funciona sem guardar o hash sensível | ⏳ Pendente |
