# Estrutura de Pastas Modularizada

## Visão Geral

```
mini_ifood/
├── .agent/
│   ├── skills/
│   └── workspace/
├── backend/
│   ├── main.py
│   ├── auth.py
│   ├── database.py
│   ├── models/                    # ← Pasta modular
│   │   ├── __init__.py
│   │   ├── user.py
│   │   ├── product.py
│   │   ├── order.py
│   │   └── order_item.py
│   ├── schemas/                   # ← Pasta modular
│   │   ├── __init__.py
│   │   ├── user.py
│   │   ├── product.py
│   │   ├── order.py
│   │   └── auth.py
│   ├── routes/                    # ← Pasta modular
│   │   ├── __init__.py
│   │   ├── auth/
│   │   │   ├── __init__.py
│   │   │   └── routes.py
│   │   ├── products/
│   │   │   ├── __init__.py
│   │   │   └── routes.py
│   │   └── orders/
│   │       ├── __init__.py
│   │       └── routes.py
│   ├── services/                  # ← NOVO: Lógica de negócio
│   │   ├── __init__.py
│   │   ├── auth_service.py
│   │   ├── product_service.py
│   │   └── order_service.py
│   ├── utils/                     # ← NOVO: Utilitários
│   │   ├── __init__.py
│   │   ├── validators.py
│   │   └── exceptions.py
│   └── migrations/                # ← NOVO: Migrações
│       ├── __init__.py
│       ├── versions/
│       │   ├── __init__.py
│       │   ├── 001_initial.py
│       │   ├── 002_add_fields.py
│       │   └── 003_...
│       └── script.py
├── frontend/
│   ├── index.html
│   ├── app.js
│   ├── styles.css
│   ├── img/
│   ├── js/                        # ← Pasta modular
│   │   ├── app.js                 # ← Entry point
│   │   ├── auth/
│   │   │   ├── auth.js            # ← Lógica auth
│   │   │   ├── api.js             # ← API calls
│   │   │   └── events.js         # ← Event listeners
│   │   ├── products/
│   │   │   ├── products.js
│   │   │   ├── api.js
│   │   │   ├── render.js         # ← Renderização
│   │   │   └── filters.js        # ← Filtros
│   │   ├── orders/
│   │   │   ├── orders.js
│   │   │   ├── api.js
│   │   │   ├── render.js
│   │   │   └── status.js
│   │   ├── cart/
│   │   │   ├── cart.js
│   │   │   ├── api.js
│   │   │   ├── render.js
│   │   │   └── storage.js        # ← localStorage
│   │   ├── admin/
│   │   │   ├── admin.js
│   │   │   ├── dashboard.js
│   │   │   └── clients.js
│   │   └── components/           # ← Componentes reutilizáveis
│   │       ├── button.js
│   │       ├── modal.js
│   │       ├── toast.js
│   │       ├── spinner.js
│   │       ├── input.js
│   │       └── card.js
│   └── css/                       # ← CSS modular
│       ├── main.css
│       ├── auth.css
│       ├── products.css
│       ├── orders.css
│       ├── cart.css
│       ├── admin.css
│       └── components/
│           ├── button.css
│           ├── modal.css
│           ├── toast.css
│           └── spinner.css
├── docs/
├── scripts/
│   ├── migrate_db.py
│   └── seed_data.py
├── app.py
├── requirements.txt
├── package.json
└── vercel.json
```

---

## Backend - Models (`backend/models/`)

```
models/
├── __init__.py          # Exporta todos os models
├── user.py              # Model User completo
├── product.py           # Model Product completo
├── order.py             # Model Order completo
└── order_item.py        # Model OrderItem completo
```

### Exemplo: `backend/models/user.py`

```python
from sqlalchemy import Column, Integer, String, Boolean
from ..database import Base

class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    password_hash = Column(String, nullable=False)
    role = Column(String, default="cliente")
    
    # Campos perfil
    nome = Column(String)
    rua = Column(String)
    numero = Column(String)
    bairro = Column(String)
    cidade = Column(String)
    complemento = Column(String)
    ponto_referencia = Column(String)
    telefone = Column(String)
    cpf = Column(String)
    numero_cartao = Column(String)
    
    # Relacionamentos
    orders = relationship("Order", back_populates="user")
```

### `backend/models/__init__.py`

```python
from .user import User
from .product import Product
from .order import Order
from .order_item import OrderItem

__all__ = ["User", "Product", "Order", "OrderItem"]
```

---

## Backend - Schemas (`backend/schemas/`)

```
schemas/
├── __init__.py
├── user.py              # UserCreate, UserResponse, UserUpdate
├── product.py           # ProductCreate, ProductResponse, ProductUpdate
├── order.py             # OrderCreate, OrderResponse, OrderUpdate
└── auth.py              # Token, LoginForm
```

### Exemplo: `backend/schemas/user.py`

```python
from pydantic import BaseModel, EmailStr, Field
from typing import Optional
from datetime import datetime

class UserBase(BaseModel):
    email: EmailStr

class UserCreate(UserBase):
    password: str = Field(..., min_length=6)
    role: Optional[str] = "cliente"

class UserUpdate(BaseModel):
    nome: Optional[str] = None
    rua: Optional[str] = None
    numero: Optional[str] = None
    bairro: Optional[str] = None
    cidade: Optional[str] = None
    complemento: Optional[str] = None
    ponto_referencia: Optional[str] = None
    telefone: Optional[str] = None
    cpf: Optional[str] = None
    numero_cartao: Optional[str] = None

class UserResponse(UserBase):
    id: int
    role: str
    nome: Optional[str] = None
    # ... outros campos
    
    class Config:
        from_attributes = True
```

---

## Backend - Routes (`backend/routes/`)

```
routes/
├── __init__.py          # Exporta todos os routers
├── auth/
│   ├── __init__.py
│   └── routes.py        # /api/auth/*
├── products/
│   ├── __init__.py
│   └── routes.py       # /api/products/*
└── orders/
    ├── __init__.py
    └── routes.py       # /api/orders/*
```

### Exemplo: `backend/routes/auth/routes.py`

```python
from fastapi import APIRouter, Depends
from ... import database, models, schemas, auth
from ...services.auth_service import AuthService

router = APIRouter(prefix="/auth", tags=["auth"])

@router.post("/register", response_model=schemas.UserResponse)
def register(user: schemas.UserCreate, db: Session = Depends(database.get_db)):
    service = AuthService(db)
    return service.create_user(user)

@router.post("/login", response_model=schemas.Token)
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(database.get_db)):
    service = AuthService(db)
    return service.authenticate_user(form_data.username, form_data.password)
```

---

## Backend - Services (`backend/services/`)

```
services/
├── __init__.py
├── auth_service.py      # Lógica de auth
├── product_service.py  # Lógica de produtos
└── order_service.py    # Lógica de pedidos
```

### Exemplo: `backend/services/auth_service.py`

```python
from sqlalchemy.orm import Session
from ... import models, schemas, auth
from ...utils.validators import validate_email, validate_password
from ...utils.exceptions import ValidationError

class AuthService:
    def __init__(self, db: Session):
        self.db = db
    
    def create_user(self, user_data: schemas.UserCreate) -> models.User:
        validate_email(user_data.email)
        validate_password(user_data.password)
        
        # Verificar email existente
        if self.db.query(models.User).filter_by(email=user_data.email).first():
            raise ValidationError("Email já registrado")
        
        # Criar usuário
        hashed = auth.get_password_hash(user_data.password)
        user = models.User(email=user_data.email, password_hash=hashed, role="cliente")
        
        self.db.add(user)
        self.db.commit()
        self.db.refresh(user)
        return user
```

---

## Backend - Utils (`backend/utils/`)

```
utils/
├── __init__.py
├── validators.py       # Validações reutilizáveis
└── exceptions.py       # Exceções customizadas
```

### Exemplo: `backend/utils/validators.py`

```python
from ...utils.exceptions import ValidationError

def validate_email(email: str) -> bool:
    import re
    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    if not re.match(pattern, email):
        raise ValidationError("Email inválido")
    return True

def validate_password(password: str) -> bool:
    if len(password) < 6:
        raise ValidationError("Senha deve ter pelo menos 6 caracteres")
    return True
```

---

## Frontend - JS (`frontend/js/`)

```
js/
├── app.js                 # Entry point
├── auth/
│   ├── auth.js            # Funções: login, register, logout
│   ├── api.js             # Chamadas: POST /api/auth/*
│   └── events.js          # Event listeners: click, submit
├── products/
│   ├── products.js        # Funções: loadProducts, filterProducts
│   ├── api.js             # GET /api/products, POST /api/products
│   ├── render.js          # renderProductList(), renderProductCard()
│   └── filters.js        # filterByCategory(), searchByName()
├── orders/
│   ├── orders.js          # Funções: loadOrders, createOrder
│   ├── api.js             # GET /api/orders, POST /api/orders
│   ├── render.js          # renderOrderList(), renderOrderDetail()
│   └── status.js          # getStatusColor(), getStatusLabel()
├── cart/
│   ├── cart.js            # Funções: addToCart, removeFromCart
│   ├── api.js             # POST /api/orders (checkout)
│   ├── render.js          # renderCart(), renderCartItem()
│   └── storage.js         # localStorage wrapper
├── admin/
│   ├── admin.js           # Funções: loadDashboard
│   ├── dashboard.js       # renderAdminBoard(), updateOrderStatus()
│   └── clients.js        # loadClients(), editClient(), deleteClient()
└── components/
    ├── button.js          # createButton(), createIconButton()
    ├── modal.js           # showModal(), hideModal(), confirmModal()
    ├── toast.js           # showToast(), showSuccess(), showError()
    ├── spinner.js         # showSpinner(), hideSpinner()
    ├── input.js           # createInput(), createSelect()
    └── card.js            # createCard(), createProductCard()
```

### Exemplo: `frontend/js/auth/auth.js`

```javascript
// filepath: frontend/js/auth/auth.js
import { api } from './api.js';
import { storage } from '../cart/storage.js';

export const auth = {
    async login(email, password) {
        const data = await api.login(email, password);
        storage.setToken(data.access_token);
        storage.setRole(data.role);
        return data;
    },
    
    async register(userData) {
        return await api.register(userData);
    },
    
    logout() {
        storage.removeToken();
        storage.removeRole();
        storage.clearCart();
        window.location.reload();
    },
    
    isAuthenticated() {
        return !!storage.getToken();
    },
    
    getRole() {
        return storage.getRole();
    }
};
```

### Exemplo: `frontend/js/auth/api.js`

```javascript
// filepath: frontend/js/auth/api.js
const API_URL = "http://127.0.0.1:8000/api";

export const api = {
    async login(email, password) {
        const formData = new URLSearchParams();
        formData.append('username', email);
        formData.append('password', password);
        
        const response = await fetch(`${API_URL}/auth/login`, {
            method: 'POST',
            body: formData,
            headers: { 'Content-Type': 'application/x-www-form-urlencoded' }
        });
        
        if (!response.ok) {
            const error = await response.json();
            throw new Error(error.detail);
        }
        
        return response.json();
    },
    
    async register(userData) {
        const response = await fetch(`${API_URL}/auth/register`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(userData)
        });
        
        if (!response.ok) {
            const error = await response.json();
            throw new Error(error.detail);
        }
        
        return response.json();
    }
};
```

---

## Frontend - Components (`frontend/js/components/`)

### Exemplo: `frontend/js/components/modal.js`

```javascript
// filepath: frontend/js/components/modal.js
export const modal = {
    show(title, content, buttons = []) {
        const modal = document.getElementById('custom-modal');
        modal.querySelector('.modal-title').textContent = title;
        modal.querySelector('.modal-content').innerHTML = content;
        
        const btnContainer = modal.querySelector('.modal-buttons');
        btnContainer.innerHTML = '';
        
        buttons.forEach(btn => {
            const button = document.createElement('button');
            button.className = btn.class || 'btn btn-primary';
            button.textContent = btn.text;
            button.onclick = () => {
                btn.onClick();
                if (btn.close !== false) this.hide();
            };
            btnContainer.appendChild(button);
        });
        
        modal.classList.remove('hidden');
    },
    
    hide() {
        document.getElementById('custom-modal').classList.add('hidden');
    },
    
    confirm(message, onConfirm) {
        this.show('Confirmar', `<p>${message}</p>`, [
            { text: 'Cancelar', class: 'btn btn-secondary', onClick: () => {} },
            { text: 'Confirmar', class: 'btn btn-danger', onClick: onConfirm }
        ]);
    }
};
```

### Exemplo: `frontend/js/components/toast.js`

```javascript
// filepath: frontend/js/components/toast.js
export const toast = {
    show(message, type = 'info', duration = 3000) {
        const container = document.getElementById('toast-container');
        const toast = document.createElement('div');
        toast.className = `toast toast-${type}`;
        toast.textContent = message;
        
        container.appendChild(toast);
        
        setTimeout(() => toast.classList.add('show'), 10);
        setTimeout(() => {
            toast.classList.remove('show');
            setTimeout(() => toast.remove(), 300);
        }, duration);
    },
    
    success(msg) { this.show(msg, 'success'); },
    error(msg) { this.show(msg, 'error'); },
    warning(msg) { this.show(msg, 'warning'); },
    info(msg) { this.show(msg, 'info'); }
};
```

---

## Frontend - CSS (`frontend/css/`)

```
css/
├── main.css              # Reset, variáveis, utilitários
├── auth.css              # Estilos de auth
├── products.css          # Estilos de produtos
├── orders.css            # Estilos de pedidos
├── cart.css              # Estilos do carrinho
├── admin.css             # Estilos de admin
└── components/
    ├── button.css
    ├── modal.css
    ├── toast.css
    └── spinner.css
```

---

## Resumo Modularização

| Camada | Antes | Depois |
|--------|-------|--------|
| **Models** | `models.py` único | `models/user.py`, `models/product.py`, ... |
| **Schemas** | `schemas.py` único | `schemas/user.py`, `schemas/product.py`, ... |
| **Routes** | Arquivos soltos | `routes/auth/routes.py`, `routes/products/...` |
| **Services** | Não existia | `services/auth_service.py`, ... |
| **Utils** | Não existia | `utils/validators.py`, `utils/exceptions.py` |
| **Frontend JS** | `app.js` único | `js/auth/auth.js`, `js/products/render.js`, ... |
| **Frontend CSS** | `styles.css` único | `css/auth.css`, `css/components/...` |
| **Components**** | Inline no HTML | `js/components/button.js`, `modal.js`, ... |

---

## Benefícios

1. **Manutenção**: Cada módulo isolado, fácil de modificar
2. **Testes**: Services podem ser testados unitariamente
3. **Reutilização**: Componentes (button, modal, toast) usados em qualquer lugar
4. **Escalabilidade**: Novas funcionalidades = nova pasta
5. **Colaboração**: Múltiplos devs podem trabalhar em módulos diferentes
6. **Type hints**: Arquivos menores = melhor análise estática