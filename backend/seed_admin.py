from database import SessionLocal
from models import User
import bcrypt

def seed_admin():
    db = SessionLocal()
    try:
        # Verificar se já existe
        admin = db.query(User).filter(User.email == "admin@mini.com").first()
        if not admin:
            # Gerar hash diretamente com bcrypt
            password = "admin123".encode('utf-8')
            hashed_pw = bcrypt.hashpw(password, bcrypt.gensalt()).decode('utf-8')
            new_admin = User(
                nome="Administrador",
                email="admin@mini.com",
                senha=hashed_pw,
                tipo="admin",
                telefone="(00) 00000-0000",
                cep="00000-000",
                rua="Rua Principal",
                numero="1",
                bairro="Centro"
            )
            db.add(new_admin)
            db.commit()
            print("Usuário Admin criado com sucesso!")
            print("Email: admin@mini.com")
            print("Senha: admin123")
        else:
            print("Usuário Admin já existe.")
    except Exception as e:
        print(f"Erro ao criar admin: {e}")
    finally:
        db.close()

if __name__ == "__main__":
    seed_admin()
