# Documentação Técnica - Projeto GPS

## Visão Geral do Projeto

Sistema web para gestão de localização e endereços com autenticação segura.

### Funcionalidades Principais

| Módulo | Descrição |
|--------|-----------|
| **Login** | Autenticação com token JWT seguro |
| **CEP** | Busca de endereço via ViaCep |
| **Mapa** | Visualização interativa com Leaflet |

---

## Stack Tecnológico

### Frontend
- HTML5 / CSS3
- JavaScript (Vanilla ou framework)
- Leaflet.js (mapas)
- Input Mask (máscaras)

### Backend
- API REST
- JWT (JSON Web Tokens)
- httpOnly Cookies

### APIs Externas
- ViaCep (consulta CEP)
- OpenStreetMap / Leaflet (mapas)
- Nominatim (geocodificação)

---

## Estrutura de Arquivos

```
projeto/
├── index.html          # Página principal
├── css/
│   └── style.css       # Estilos
├── js/
│   ├── auth.js        # Autenticação
│   ├── cep.js         # Consulta CEP
│   └── map.js         # Mapa
└── api/
    └── auth.php       # Endpoints (se PHP)
```

---

## Fluxo de Usuário

```mermaid
graph TD
    A[Login] -->|Sucesso| B[Token JWT]
    B -->|Armazenar| C[httpOnly Cookie]
    C --> D[Modal CEP]
    D -->|Buscar| E[ViaCep API]
    E -->|Retorno| F[Exibir Endereço]
    F --> G[Mapa Localização]
```

---

## Segurança

### Armazenamento de Token
- **httpOnly cookies** - Impermeável a XSS
- **Secure flag** - Apenas HTTPS
- **SameSite** - Proteção CSRF
- **Expiration** - Tempo definido

### Referências de Segurança
- [OWASP Authentication Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html)
- [OWASP HTML5 Security](https://cheatsheetseries.owasp.org/cheatsheets/HTML5_Security_Cheat_Sheet.html)

---

## Data de Criação
2026-04-25

## Última Atualização
2026-04-25