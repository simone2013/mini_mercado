# Task 007: Gestão de Clientes (CRUD)

## Descrição
Desenvolver um módulo administrativo para gerenciar os clientes de entrega. Os dados serão armazenados em um banco de dados SQLite e incluirão informações essenciais com máscaras de entrada.

## Sub-tasks
- [x] **Configuração do Banco de Dados**: Inicializar SQLite e criar a tabela `clients`.
- [x] **API Backend**: Criar rotas CRUD (Listar, Cadastrar, Atualizar, Excluir) para clientes.
- [x] **Interface Administrativa**: Criar página `clientes.html` com tabela e formulário de cadastro.
- [x] **Máscaras e Validação**: Implementar máscaras para CPF, Telefone e CEP no frontend.
- [x] **Integração ViaCEP**: Buscar endereço automaticamente ao digitar o CEP.
- [x] **Vínculo com Entregas**: Adaptar a criação de entregas para selecionar um cliente cadastrado.

## Requisitos Técnicos
- **Banco de Dados**: SQLite3.
- **Campos**:
    - `cpf`: Texto (Primary Key / ID). Máscara: `000.000.000-00`.
    - `nome`: Texto.
    - `telefone`: Texto. Máscara: `(00) 00000-0000`.
    - `cep`: Texto. Máscara: `00000-000`.
    - `endereco`: Texto (Rua, Número, Bairro, Cidade).
- **Frontend**: Vanilla JS, CSS Glassmorphism, IMask (para máscaras).

## Critérios de Aceite
- [ ] O administrador consegue cadastrar um cliente e os dados persistem no SQLite.
- [ ] Todos os campos obrigatórios possuem máscaras funcionando.
- [ ] É possível listar e excluir clientes da base.
- [ ] O endereço do cliente é recuperado via CEP.

## Notas
- O endereço do comércio (origem) será fixo nas configurações do sistema inicialmente.
