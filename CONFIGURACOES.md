# Configurações do Sistema de Presença QR Code

## Configurações Básicas

### Porta do Servidor
```python
# No arquivo main.py, linha final:
uvicorn.run(app, host="0.0.0.0", port=8000)  # Altere aqui
```

### Banco de Dados
```python
# No arquivo main.py:
SQLALCHEMY_DATABASE_URL = "sqlite:///./presenca.db"  # Altere aqui
```

## Personalizações Visuais

### Cores Principais
```css
/* No arquivo static/style.css: */
:root {
    --primary-gradient: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    --secondary-color: #f8f9fa;
    --success-color: #28a745;
    --warning-color: #ffc107;
    --danger-color: #dc3545;
    --info-color: #17a2b8;
}
```

### Logo e Título
```html
<!-- Nos arquivos templates/*.html: -->
<h1 class="display-5 fw-bold mb-3">
    <i class="fas fa-qrcode me-3"></i>
    Sistema de Presença QR Code  <!-- Altere aqui -->
</h1>
```

## Configurações de Segurança

### Validação de Presença
```python
# No arquivo main.py, função registrar_presenca:
# Verificar se já registrou presença hoje
hoje = datetime.now().date()
presenca_hoje = db.query(Presenca).filter(
    Presenca.aluno_id == aluno.id,
    Presenca.data_hora >= datetime.combine(hoje, datetime.min.time())
).first()

if presenca_hoje:
    raise HTTPException(status_code=400, detail="Presença já registrada hoje")
```

## Configurações de Scanner

### Configuração da Câmera
```javascript
// No arquivo templates/scanner.html:
const config = { 
    fps: 10,  // Frames por segundo
    qrbox: { width: 250, height: 250 }  // Tamanho da área de scan
};
```

### Tipos de Transporte
```html
<!-- No arquivo templates/scanner.html: -->
<select class="form-select" id="tipoTransporte">
    <option value="">Selecione...</option>
    <option value="Van">Van</option>
    <option value="Ônibus">Ônibus</option>
    <option value="Carro">Carro</option>
    <option value="Outro">Outro</option>
</select>
```

## Configurações de Relatórios

### Período Padrão
```javascript
// No arquivo templates/dashboard.html:
const hoje = new Date();
const inicioSemana = new Date(hoje);
inicioSemana.setDate(hoje.getDate() - 7);  // Altere o número de dias
```

### Gráficos
```javascript
// Configuração dos gráficos Chart.js:
presencasChart = new Chart(ctxPresencas, {
    type: 'line',  // Tipo: line, bar, pie, doughnut
    data: {
        // ... dados
    },
    options: {
        responsive: true,
        scales: {
            y: {
                beginAtZero: true
            }
        }
    }
});
```

## Configurações de Backup

### Backup Automático (Exemplo)
```python
# Adicione ao main.py:
import shutil
from datetime import datetime

def backup_database():
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_name = f"presenca_backup_{timestamp}.db"
    shutil.copy2("presenca.db", f"backups/{backup_name}")
    print(f"Backup criado: {backup_name}")
```

## Configurações de Log

### Log de Atividades
```python
# Adicione ao main.py:
import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('sistema.log'),
        logging.StreamHandler()
    ]
)
```

## Configurações de Email (Futuro)

### SMTP Settings
```python
# Para futuras implementações:
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587
SMTP_USERNAME = "seu_email@gmail.com"
SMTP_PASSWORD = "sua_senha_app"
```

## Configurações de Notificações

### Webhook (Futuro)
```python
# Para integração com sistemas externos:
WEBHOOK_URL = "https://api.exemplo.com/webhook"
WEBHOOK_SECRET = "seu_secret_key"
```

## Configurações de Performance

### Cache
```python
# Para melhorar performance:
from functools import lru_cache

@lru_cache(maxsize=128)
def get_aluno_by_qr(qr_code: str):
    # Implementação com cache
    pass
```

### Limite de Requisições
```python
# Para evitar spam:
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address

limiter = Limiter(key_func=get_remote_address)
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

@app.post("/api/presenca")
@limiter.limit("10/minute")  # Máximo 10 presenças por minuto
async def registrar_presenca(request: Request, ...):
    # Implementação
    pass
```

## Configurações de Desenvolvimento

### Debug Mode
```python
# No arquivo main.py:
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        app, 
        host="0.0.0.0", 
        port=8000,
        reload=True,  # Ativar reload em desenvolvimento
        log_level="debug"  # Log detalhado
    )
```

### Variáveis de Ambiente
```python
# Criar arquivo .env:
import os
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./presenca.db")
DEBUG = os.getenv("DEBUG", "False").lower() == "true"
SECRET_KEY = os.getenv("SECRET_KEY", "sua_chave_secreta")
```

## Configurações de Produção

### Gunicorn (Linux)
```bash
# Instalar gunicorn:
pip install gunicorn

# Executar em produção:
gunicorn main:app -w 4 -k uvicorn.workers.UvicornWorker --bind 0.0.0.0:8000
```

### Nginx (Proxy Reverso)
```nginx
server {
    listen 80;
    server_name seu_dominio.com;
    
    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

## Configurações de Monitoramento

### Health Check
```python
@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "timestamp": datetime.utcnow(),
        "version": "1.0.0"
    }
```

### Métricas
```python
# Para monitoramento de uso:
@app.middleware("http")
async def add_process_time_header(request: Request, call_next):
    start_time = time.time()
    response = await call_next(request)
    process_time = time.time() - start_time
    response.headers["X-Process-Time"] = str(process_time)
    return response
```

---

**Nota**: Estas configurações são opcionais e podem ser implementadas conforme necessário. O sistema funciona perfeitamente com as configurações padrão.
