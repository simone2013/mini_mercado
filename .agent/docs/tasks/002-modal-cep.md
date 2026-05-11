# Task 002: Modal de CEP

## Descrição
Criar modal para inserção do CEP do usuário após login, com máscara e validação.

## Subtarefas

### 2.1 Estrutura do Modal
- [x] Criar overlay backdrop com opacity
- [x] Criar container do modal centralizado
- [x] Adicionar botão de fechar (X)
- [x] Adicionar título "Informe seu CEP"
- [x] Criar campo de input com máscara
- [x] Adicionar botão "Buscar"

### 2.2 Máscara de CEP
- [x] Implementar máscara: 00000-000
- [x] Permitir apenas números
- [x] Auto-formatação enquanto digita
- [x] Limitar a 8 dígitos

### 2.3 Validação de CEP
- [x] Validar se CEP está no formato correto
- [x] Validar se dígitos são numéricos
- [x] Exibir erro se formato inválido

### 2.4 Integração ViaCep
- [x] Consumir API ViaCep (https://viacep.com.br/ws/{cep}/json/)
- [x] Tratar sucesso: preencher endereço
- [x] Tratar erro: CEP não encontrado
- [x] Tratar erro: falha de conexão

### 2.5 Exibição do Endereço
- [x] Exibir logradouro
- [x] Exibir bairro
- [x] Exibir cidade
- [x] Exibir estado (UF)
- [x] Exibir complemento (se disponível)

---

## Referências
- [ViaCep API](https://viacep.com.br/)
- [Input Mask Guide](https://github.com/estevanmaito/inputmask-bootstrap)

## Status
- [ ] Pendente
- [ ] Em Andamento
- [ ] Concluído