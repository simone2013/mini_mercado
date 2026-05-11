from fastapi import FastAPI, Depends, HTTPException, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from typing import List
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
import os
from datetime import datetime, timedelta

from models import Base
from database import engine
import models, schemas, database, auth

# Inicializar banco de dados
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Mini Mercado API")

# Servir arquivos estáticos do frontend
frontend_path = os.path.join(os.path.dirname(__file__), "..", "frontend")
app.mount("/static", StaticFiles(directory=frontend_path), name="static")

@app.get("/")
async def read_index():
    return FileResponse(os.path.join(frontend_path, "login.html"))

@app.get("/login.html")
async def read_login():
    return FileResponse(os.path.join(frontend_path, "login.html"))

@app.get("/admin.html")
async def read_admin():
    return FileResponse(os.path.join(frontend_path, "admin.html"))

@app.get("/register.html")
async def read_register():
    return FileResponse(os.path.join(frontend_path, "register.html"))

@app.get("/clients.html")
async def read_clients():
    return FileResponse(os.path.join(frontend_path, "clients.html"))

@app.get("/products.html")
async def read_products():
    return FileResponse(os.path.join(frontend_path, "products.html"))

@app.get("/dashboard.html")
async def read_dashboard():
    return FileResponse(os.path.join(frontend_path, "dashboard.html"))

@app.get("/reports.html")
async def read_reports():
    return FileResponse(os.path.join(frontend_path, "reports.html"))

@app.get("/charts.html")
async def read_charts():
    return FileResponse(os.path.join(frontend_path, "charts.html"))

@app.get("/style.css")
async def read_css():
    return FileResponse(os.path.join(frontend_path, "style.css"))

@app.get("/script.js")
async def read_js():
    return FileResponse(os.path.join(frontend_path, "script.js"))

@app.get("/notifications.js")
async def read_notifications():
    return FileResponse(os.path.join(frontend_path, "notifications.js"))

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Gerenciador de conexões WebSocket
class ConnectionManager:
    def __init__(self):
        self.active_connections: List[WebSocket] = []

    async def connect(self, websocket: WebSocket):
        await websocket.accept()
        self.active_connections.append(websocket)
        print(f"DEBUG: WebSocket conectado! Total: {len(self.active_connections)}")

    def disconnect(self, websocket: WebSocket):
        self.active_connections.remove(websocket)

    async def broadcast(self, message: dict):
        print(f"DEBUG: Broadcast enviado: {message}")
        for connection in self.active_connections[:]: # Use a copy to avoid issues if disconnecting during loop
            try:
                await connection.send_json(message)
            except Exception as e:
                print(f"DEBUG: Falha ao enviar para conexão: {e}")
                self.active_connections.remove(connection)

manager = ConnectionManager()

@app.get("/api/debug/ws")
async def debug_ws():
    return {"active_connections": len(manager.active_connections)}

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await manager.connect(websocket)
    try:
        while True:
            await websocket.receive_text()
    except WebSocketDisconnect:
        manager.disconnect(websocket)

# --- ROTAS DE AUTENTICAÇÃO ---

@app.post("/api/auth/register", response_model=schemas.UserResponse)
def register(user: schemas.UserCreate, db: Session = Depends(database.get_db)):
    db_user = db.query(models.User).filter(models.User.email == user.email).first()
    if db_user:
        raise HTTPException(status_code=400, detail="Email já cadastrado")
    
    hashed_password = auth.get_password_hash(user.senha)
    new_user = models.User(**user.dict(exclude={"senha"}), senha=hashed_password)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

@app.post("/api/auth/login")
def login(form_data: schemas.UserLogin, db: Session = Depends(database.get_db)): # Simplified for testing
    user = db.query(models.User).filter(models.User.email == form_data.email).first()
    if not user or not auth.verify_password(form_data.senha, user.senha):
        raise HTTPException(status_code=401, detail="Email ou senha incorretos")
    
    access_token = auth.create_access_token(data={"id": user.id, "tipo": user.tipo})
    return {"token": access_token, "user": {"id": user.id, "nome": user.nome, "tipo": user.tipo}}

@app.put("/api/auth/update-password")
def update_password(data: schemas.UserUpdatePassword, current_user: models.User = Depends(auth.get_current_user), db: Session = Depends(database.get_db)):
    current_user.senha = auth.get_password_hash(data.novaSenha)
    db.commit()
    return {"message": "Senha atualizada com sucesso"}

# --- ROTAS DE CLIENTES ---

@app.get("/api/clientes", response_model=List[schemas.UserResponse])
def get_clients(db: Session = Depends(database.get_db), current_user: models.User = Depends(auth.is_admin)):
    return db.query(models.User).filter(models.User.tipo == "cliente").all()

@app.post("/api/clientes", response_model=schemas.UserResponse)
def create_client(client: schemas.UserBase, db: Session = Depends(database.get_db), current_user: models.User = Depends(auth.is_admin)):
    client_data = client.dict()
    client_data.pop("tipo", None) # Evitar duplicata
    new_client = models.User(**client_data, tipo="cliente", senha=auth.get_password_hash("123456"))
    db.add(new_client)
    db.commit()
    db.refresh(new_client)
    return new_client

@app.put("/api/clientes/{id}", response_model=schemas.UserResponse)
def update_client(id: int, client_update: schemas.UserBase, db: Session = Depends(database.get_db), current_user: models.User = Depends(auth.is_admin)):
    db_client = db.query(models.User).filter(models.User.id == id, models.User.tipo == "cliente").first()
    if not db_client:
        raise HTTPException(status_code=404, detail="Cliente não encontrado")
    
    for key, value in client_update.dict().items():
        if key != "tipo": # Não permitir alterar o tipo via rota de cliente
            setattr(db_client, key, value)
    
    db.commit()
    db.refresh(db_client)
    return db_client

@app.delete("/api/clientes/{id}")
def delete_client(id: int, db: Session = Depends(database.get_db), current_user: models.User = Depends(auth.is_admin)):
    db_client = db.query(models.User).filter(models.User.id == id, models.User.tipo == "cliente").first()
    if not db_client:
        raise HTTPException(status_code=404, detail="Cliente não encontrado")
    
    db.delete(db_client)
    db.commit()
    return {"message": "Cliente removido com sucesso"}

# --- ROTAS DE PRODUTOS ---

@app.get("/api/produtos", response_model=List[schemas.ProductResponse])
def get_products(db: Session = Depends(database.get_db)):
    return db.query(models.Product).all()

@app.post("/api/produtos", response_model=schemas.ProductResponse)
async def create_product(product: schemas.ProductCreate, db: Session = Depends(database.get_db), current_user: models.User = Depends(auth.is_admin)):
    db_product = models.Product(**product.dict())
    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    
    # Registrar movimento inicial se houver estoque
    if db_product.estoque_atual > 0:
        mov = models.StockMovement(
            product_id=db_product.id,
            quantidade=db_product.estoque_atual,
            tipo="entrada",
            preco_venda_momento=db_product.preco,
            preco_custo_momento=db_product.preco_custo
        )
        db.add(mov)
        db.commit()

    # Alertas via WebSocket no cadastro
    if db_product.estoque_atual <= 0:
        await manager.broadcast({"event": "estoque_zerado", "nome": db_product.nome, "id": db_product.id})
    elif db_product.estoque_atual <= db_product.estoque_minimo:
        await manager.broadcast({"event": "estoque_baixo", "nome": db_product.nome, "id": db_product.id, "quantidade": db_product.estoque_atual})
        
    return db_product

@app.put("/api/produtos/{id}", response_model=schemas.ProductResponse)
async def update_product(id: int, product_update: schemas.ProductCreate, db: Session = Depends(database.get_db), current_user: models.User = Depends(auth.is_admin)):
    db_product = db.query(models.Product).filter(models.Product.id == id).first()
    if not db_product:
        raise HTTPException(status_code=404, detail="Produto não encontrado")
    
    old_stock = db_product.estoque_atual
    
    for key, value in product_update.dict().items():
        setattr(db_product, key, value)
    
    new_stock = db_product.estoque_atual
    diff = new_stock - old_stock
    
    if diff != 0:
        mov = models.StockMovement(
            product_id=db_product.id,
            quantidade=diff,
            tipo="entrada" if diff > 0 else "saida",
            preco_venda_momento=db_product.preco,
            preco_custo_momento=db_product.preco_custo
        )
        db.add(mov)
        
        if diff < 0: # Foi uma venda
            db_product.vendas_totais += abs(diff)

    db.commit()
    db.refresh(db_product)

    if db_product.estoque_atual <= 0:
        await manager.broadcast({"event": "estoque_zerado", "nome": db_product.nome, "id": db_product.id})
    elif db_product.estoque_atual <= db_product.estoque_minimo:
        await manager.broadcast({"event": "estoque_baixo", "nome": db_product.nome, "id": db_product.id, "quantidade": db_product.estoque_atual})
    
    return db_product

@app.get("/api/produtos/{id}", response_model=schemas.ProductResponse)
def get_product(id: int, db: Session = Depends(database.get_db)):
    db_product = db.query(models.Product).filter(models.Product.id == id).first()
    if not db_product:
        raise HTTPException(status_code=404, detail="Produto não encontrado")
    return db_product

@app.delete("/api/produtos/{id}")
def delete_product(id: int, db: Session = Depends(database.get_db), current_user: models.User = Depends(auth.is_admin)):
    db_product = db.query(models.Product).filter(models.Product.id == id).first()
    if not db_product:
        raise HTTPException(status_code=404, detail="Produto não encontrado")
    
    db.delete(db_product)
    db.commit()
    return {"message": "Produto removido com sucesso"}

# --- ROTAS DE DASHBOARD ---

@app.get("/api/admin/dashboard-stats")
def get_dashboard_stats(db: Session = Depends(database.get_db), current_user: models.User = Depends(auth.is_admin)):
    products = db.query(models.Product).all()
    clients_count = db.query(models.User).filter(models.User.tipo == "cliente").count()
    
    total_products = len(products)
    products_in_stock = sum(1 for p in products if p.estoque_atual > 0)
    products_low_stock = sum(1 for p in products if 0 < p.estoque_atual <= p.estoque_minimo)
    products_out_of_stock = sum(1 for p in products if p.estoque_atual <= 0)
    
    total_inventory_value = sum(p.preco * p.estoque_atual for p in products)
    
    # Top 5 most sold products
    top_sold = sorted(products, key=lambda p: p.vendas_totais, reverse=True)[:5]
    top_sold_data = [{"nome": p.nome, "vendas": p.vendas_totais} for p in top_sold]
    
    return {
        "total_products": total_products,
        "products_in_stock": products_in_stock,
        "products_low_stock": products_low_stock,
        "products_out_of_stock": products_out_of_stock,
        "clients_count": clients_count,
        "total_inventory_value": float(total_inventory_value),
        "top_sold": top_sold_data
    }

@app.get("/api/admin/reports/daily")
def get_daily_report(db: Session = Depends(database.get_db), current_user: models.User = Depends(auth.is_admin)):
    today = datetime.utcnow().replace(hour=0, minute=0, second=0, microsecond=0)
    tomorrow = today + timedelta(days=1)
    
    movements = db.query(models.StockMovement).filter(
        models.StockMovement.data >= today,
        models.StockMovement.data < tomorrow
    ).all()
    
    products = db.query(models.Product).all()
    
    sold_items = [m for m in movements if m.tipo == "saida"]
    added_items = [m for m in movements if m.tipo == "entrada"]
    
    total_sold_value = sum(abs(m.quantidade) * m.preco_venda_momento for m in sold_items)
    total_cost_value = sum(abs(m.quantidade) * m.preco_custo_momento for m in sold_items)
    estimated_profit = total_sold_value - total_cost_value
    
    # Produto mais vendido no dia
    from collections import defaultdict
    daily_sales = defaultdict(int)
    for m in sold_items:
        daily_sales[m.product_id] += abs(m.quantidade)
    
    top_product_id = max(daily_sales, key=daily_sales.get) if daily_sales else None
    top_product = db.query(models.Product).filter(models.Product.id == top_product_id).first() if top_product_id else None
    
    # Produtos sem movimentação
    moved_ids = {m.product_id for m in movements}
    no_movement = [p.nome for p in products if p.id not in moved_ids]
    
    # Detalhes de entrada/saída
    # Group by product
    summary = []
    for p in products:
        p_movs = [m for m in movements if m.product_id == p.id]
        if not p_movs: continue
        
        in_qty = sum(m.quantidade for m in p_movs if m.tipo == "entrada")
        out_qty = sum(abs(m.quantidade) for m in p_movs if m.tipo == "saida")
        
        summary.append({
            "nome": p.nome,
            "entradas": in_qty,
            "saidas": out_qty,
            "restante": p.estoque_atual
        })

    return {
        "date": today.strftime("%d/%m/%Y"),
        "total_sold_value": float(total_sold_value),
        "estimated_profit": float(estimated_profit),
        "top_product": top_product.nome if top_product else "Nenhum",
        "no_movement_count": len(no_movement),
        "no_movement_list": no_movement[:10], # Limit to 10 for display
        "summary": summary
    }

@app.get("/api/admin/reports/sales-history")
def get_sales_history(db: Session = Depends(database.get_db), current_user: models.User = Depends(auth.is_admin)):
    # Ultimos 7 dias
    end_date = datetime.utcnow()
    start_date = end_date - timedelta(days=7)
    
    movements = db.query(models.StockMovement).filter(
        models.StockMovement.tipo == "saida",
        models.StockMovement.data >= start_date
    ).all()
    
    history = {}
    # Inicializar os últimos 7 dias com zero
    for i in range(7):
        day = (end_date - timedelta(days=i)).strftime("%d/%m")
        history[day] = 0
        
    for m in movements:
        day = m.data.strftime("%d/%m")
        if day in history:
            history[day] += abs(m.quantidade)
            
    # Converter para lista ordenada por data
    sorted_history = [{"data": k, "vendas": v} for k, v in sorted(history.items(), key=lambda x: datetime.strptime(x[0], "%d/%m"))]
    
    return sorted_history

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=3000)
