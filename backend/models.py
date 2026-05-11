from sqlalchemy import Column, Integer, String, Enum, Numeric, DateTime, ForeignKey
from database import Base
import enum
from datetime import datetime

class UserType(enum.Enum):
    admin = "admin"
    cliente = "cliente"

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String(255), nullable=False)
    email = Column(String(255), unique=True, index=True, nullable=False)
    senha = Column(String(255), nullable=False)
    tipo = Column(String(50), default="cliente") # admin ou cliente
    telefone = Column(String(20))
    cep = Column(String(9))
    rua = Column(String(255))
    numero = Column(String(20))
    cpf = Column(String(14))
    bairro = Column(String(100))

class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String(255), nullable=False)
    marca = Column(String(100), nullable=False)
    preco = Column(Numeric(10, 2), nullable=False)
    preco_custo = Column(Numeric(10, 2), default=0)
    estoque_atual = Column(Integer, default=0)
    estoque_minimo = Column(Integer, default=0)
    vendas_totais = Column(Integer, default=0)

class StockMovement(Base):
    __tablename__ = "stock_movements"

    id = Column(Integer, primary_key=True, index=True)
    product_id = Column(Integer, ForeignKey("products.id"))
    quantidade = Column(Integer, nullable=False) # Positivo entrada, Negativo saída
    tipo = Column(String(50)) # "entrada" ou "saida"
    data = Column(DateTime, default=datetime.utcnow)
    preco_venda_momento = Column(Numeric(10, 2))
    preco_custo_momento = Column(Numeric(10, 2))
