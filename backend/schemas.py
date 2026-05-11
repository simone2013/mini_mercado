from pydantic import BaseModel, EmailStr
from typing import Optional
from decimal import Decimal

class UserBase(BaseModel):
    nome: str
    email: EmailStr
    tipo: str = "cliente"
    telefone: Optional[str] = None
    cep: Optional[str] = None
    rua: Optional[str] = None
    numero: Optional[str] = None
    cpf: Optional[str] = None
    bairro: Optional[str] = None

class UserCreate(UserBase):
    senha: str

class UserLogin(BaseModel):
    email: EmailStr
    senha: str

class UserUpdatePassword(BaseModel):
    novaSenha: str

class UserResponse(UserBase):
    id: int
    class Config:
        from_attributes = True

class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    id: Optional[int] = None
    tipo: Optional[str] = None

class ProductBase(BaseModel):
    nome: str
    marca: str
    preco: Decimal
    preco_custo: Decimal = 0
    estoque_atual: int = 0
    estoque_minimo: int = 0
    vendas_totais: int = 0

class ProductCreate(ProductBase):
    pass

class ProductResponse(ProductBase):
    id: int
    class Config:
        from_attributes = True
