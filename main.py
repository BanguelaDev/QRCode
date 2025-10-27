from fastapi import FastAPI, HTTPException, Depends, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse, JSONResponse
from sqlalchemy import create_engine, Column, Integer, String, DateTime, Boolean
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session
from datetime import datetime
import qrcode
import io
import base64
import os
from typing import List, Optional
import uuid

# Configuração do banco de dados
SQLALCHEMY_DATABASE_URL = "sqlite:///./presenca.db"
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# Modelos do banco de dados
class Aluno(Base):
    __tablename__ = "alunos"
    
    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String, index=True)
    matricula = Column(String, unique=True, index=True)
    qr_code = Column(String, unique=True, index=True)
    ativo = Column(Boolean, default=True)
    data_criacao = Column(DateTime, default=datetime.utcnow)

class Presenca(Base):
    __tablename__ = "presencas"
    
    id = Column(Integer, primary_key=True, index=True)
    aluno_id = Column(Integer, index=True)
    aluno_nome = Column(String)
    data_hora = Column(DateTime, default=datetime.utcnow)
    localizacao = Column(String, nullable=True)
    tipo_transporte = Column(String, nullable=True)

# Criar tabelas
Base.metadata.create_all(bind=engine)

# Inicializar FastAPI
app = FastAPI(title="Sistema de Presença QR Code")

# Configurar templates e arquivos estáticos
templates = Jinja2Templates(directory="templates")
app.mount("/static", StaticFiles(directory="static"), name="static")

# Dependency para obter sessão do banco
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.get("/scanner", response_class=HTMLResponse)
async def scanner(request: Request):
    return templates.TemplateResponse("scanner.html", {"request": request})

@app.get("/dashboard", response_class=HTMLResponse)
async def dashboard(request: Request):
    return templates.TemplateResponse("dashboard.html", {"request": request})

@app.post("/api/alunos")
async def criar_aluno(nome: str, matricula: str, db: Session = Depends(get_db)):
    # Gerar QR Code único
    qr_code_id = str(uuid.uuid4())
    
    # Verificar se matrícula já existe
    if db.query(Aluno).filter(Aluno.matricula == matricula).first():
        raise HTTPException(status_code=400, detail="Matrícula já existe")
    
    aluno = Aluno(
        nome=nome,
        matricula=matricula,
        qr_code=qr_code_id
    )
    
    db.add(aluno)
    db.commit()
    db.refresh(aluno)
    
    return {"id": aluno.id, "nome": aluno.nome, "matricula": aluno.matricula, "qr_code": aluno.qr_code}

@app.get("/api/alunos")
async def listar_alunos(db: Session = Depends(get_db)):
    alunos = db.query(Aluno).filter(Aluno.ativo == True).all()
    return [{"id": aluno.id, "nome": aluno.nome, "matricula": aluno.matricula, "qr_code": aluno.qr_code} for aluno in alunos]

@app.get("/api/qr/{qr_code}")
async def gerar_qr_code(qr_code: str):
    qr = qrcode.QRCode(version=1, box_size=10, border=5)
    qr.add_data(qr_code)
    qr.make(fit=True)
    
    img = qr.make_image(fill_color="black", back_color="white")
    
    # Converter para base64
    buffer = io.BytesIO()
    img.save(buffer, format='PNG')
    img_str = base64.b64encode(buffer.getvalue()).decode()
    
    return {"qr_code": qr_code, "qr_image": f"data:image/png;base64,{img_str}"}

@app.post("/api/presenca")
async def registrar_presenca(qr_code: str, localizacao: Optional[str] = None, tipo_transporte: Optional[str] = None, db: Session = Depends(get_db)):
    # Buscar aluno pelo QR Code
    aluno = db.query(Aluno).filter(Aluno.qr_code == qr_code, Aluno.ativo == True).first()
    
    if not aluno:
        raise HTTPException(status_code=404, detail="Aluno não encontrado")
    
    # Verificar se já registrou presença hoje
    hoje = datetime.now().date()
    presenca_hoje = db.query(Presenca).filter(
        Presenca.aluno_id == aluno.id,
        Presenca.data_hora >= datetime.combine(hoje, datetime.min.time())
    ).first()
    
    if presenca_hoje:
        raise HTTPException(status_code=400, detail="Presença já registrada hoje")
    
    # Registrar presença
    presenca = Presenca(
        aluno_id=aluno.id,
        aluno_nome=aluno.nome,
        localizacao=localizacao,
        tipo_transporte=tipo_transporte
    )
    
    db.add(presenca)
    db.commit()
    db.refresh(presenca)
    
    return {
        "id": presenca.id,
        "aluno_nome": presenca.aluno_nome,
        "data_hora": presenca.data_hora,
        "localizacao": presenca.localizacao,
        "tipo_transporte": presenca.tipo_transporte
    }

@app.get("/api/presencas")
async def listar_presencas(data: Optional[str] = None, db: Session = Depends(get_db)):
    query = db.query(Presenca)
    
    if data:
        try:
            data_filtro = datetime.strptime(data, "%Y-%m-%d").date()
            query = query.filter(
                Presenca.data_hora >= datetime.combine(data_filtro, datetime.min.time()),
                Presenca.data_hora < datetime.combine(data_filtro, datetime.max.time())
            )
        except ValueError:
            raise HTTPException(status_code=400, detail="Formato de data inválido. Use YYYY-MM-DD")
    
    presencas = query.order_by(Presenca.data_hora.desc()).all()
    
    return [
        {
            "id": p.id,
            "aluno_nome": p.aluno_nome,
            "data_hora": p.data_hora,
            "localizacao": p.localizacao,
            "tipo_transporte": p.tipo_transporte
        }
        for p in presencas
    ]

@app.get("/api/relatorio")
async def relatorio_presencas(data_inicio: str, data_fim: str, db: Session = Depends(get_db)):
    try:
        inicio = datetime.strptime(data_inicio, "%Y-%m-%d").date()
        fim = datetime.strptime(data_fim, "%Y-%m-%d").date()
    except ValueError:
        raise HTTPException(status_code=400, detail="Formato de data inválido. Use YYYY-MM-DD")
    
    presencas = db.query(Presenca).filter(
        Presenca.data_hora >= datetime.combine(inicio, datetime.min.time()),
        Presenca.data_hora <= datetime.combine(fim, datetime.max.time())
    ).all()
    
    # Contar presenças por aluno
    contadores = {}
    for presenca in presencas:
        if presenca.aluno_nome not in contadores:
            contadores[presenca.aluno_nome] = 0
        contadores[presenca.aluno_nome] += 1
    
    return {
        "periodo": {"inicio": data_inicio, "fim": data_fim},
        "total_presencas": len(presencas),
        "presencas_por_aluno": contadores,
        "detalhes": [
            {
                "aluno_nome": p.aluno_nome,
                "data_hora": p.data_hora,
                "localizacao": p.localizacao,
                "tipo_transporte": p.tipo_transporte
            }
            for p in presencas
        ]
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
