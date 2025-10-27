# Sistema de Presença QR Code

Um sistema completo e eficiente para controle de presença escolar usando QR Codes, desenvolvido com FastAPI, SQLite e interface web responsiva.

## 🚀 Funcionalidades

- **Cadastro de Alunos**: Sistema automático de geração de QR Codes únicos
- **Scanner QR Code**: Interface para escaneamento via câmera ou entrada manual
- **Registro de Presença**: Controle de presença com data, hora e localização
- **Dashboard Completo**: Relatórios e estatísticas em tempo real
- **Interface Responsiva**: Funciona perfeitamente em desktop e mobile
- **Relatórios Detalhados**: Exportação de dados por período

## 🛠️ Tecnologias Utilizadas

- **Backend**: FastAPI (Python)
- **Banco de Dados**: SQLite
- **Frontend**: HTML5, CSS3, JavaScript, Bootstrap 5
- **QR Code**: Biblioteca qrcode (Python)
- **Scanner**: html5-qrcode (JavaScript)
- **Gráficos**: Chart.js

## 📋 Pré-requisitos

- Python 3.8 ou superior
- Navegador web moderno com suporte a câmera
- Conexão com internet (para CDNs)

## 🚀 Instalação e Execução

### 1. Clone ou baixe o projeto
```bash
# Se usando git
git clone <url-do-repositorio>
cd QRCode

# Ou simplesmente baixe os arquivos para uma pasta
```

### 2. Instale as dependências
```bash
pip install -r requirements.txt
```

### 3. Execute o sistema
```bash
python main.py
```

### 4. Acesse o sistema
Abra seu navegador e acesse: `http://localhost:8000`

## 📱 Como Usar

### Para Administradores:

1. **Cadastrar Alunos**:
   - Acesse a página inicial
   - Clique em "Cadastrar Aluno"
   - Preencha nome e matrícula
   - O sistema gerará automaticamente um QR Code único

2. **Imprimir QR Codes**:
   - Clique em "Ver Alunos"
   - Clique em "Ver QR Code" para cada aluno
   - Imprima o QR Code gerado

### Para Motoristas/Responsáveis:

1. **Escanear Presença**:
   - Acesse a página "Scanner"
   - Clique em "Iniciar Scanner"
   - Aponte a câmera para o QR Code do aluno
   - A presença será registrada automaticamente

2. **Entrada Manual**:
   - Se o scanner não funcionar, use a entrada manual
   - Digite ou cole o código QR do aluno
   - Clique em "Registrar"

### Para Visualizar Relatórios:

1. **Dashboard**:
   - Acesse a página "Dashboard"
   - Visualize estatísticas em tempo real
   - Veja gráficos de presença por dia e por aluno

2. **Relatórios Detalhados**:
   - Use os filtros de data
   - Clique em "Gerar Relatório" para exportar dados

## 🔧 Configurações Avançadas

### Modificar Porta do Servidor
No arquivo `main.py`, linha final:
```python
uvicorn.run(app, host="0.0.0.0", port=8000)  # Altere a porta aqui
```

### Configurar Banco de Dados
O sistema usa SQLite por padrão. Para usar outro banco:
1. Modifique a linha `SQLALCHEMY_DATABASE_URL` no arquivo `main.py`
2. Instale o driver apropriado (ex: psycopg2 para PostgreSQL)

### Personalizar Interface
- Edite os arquivos em `templates/` para modificar as páginas
- Edite `static/style.css` para personalizar o visual
- As cores principais estão definidas em `:root` no CSS

## 📊 Estrutura do Banco de Dados

### Tabela `alunos`:
- `id`: ID único do aluno
- `nome`: Nome completo do aluno
- `matricula`: Matrícula escolar
- `qr_code`: Código QR único
- `ativo`: Status do aluno (ativo/inativo)
- `data_criacao`: Data de cadastro

### Tabela `presencas`:
- `id`: ID único da presença
- `aluno_id`: ID do aluno
- `aluno_nome`: Nome do aluno (para facilitar consultas)
- `data_hora`: Data e hora da presença
- `localizacao`: Local onde foi registrada a presença
- `tipo_transporte`: Tipo de transporte utilizado

## 🔒 Segurança

- Cada aluno possui um QR Code único e não previsível
- Validação de presença única por dia por aluno
- Interface responsiva e segura
- Dados armazenados localmente (SQLite)

## 🐛 Solução de Problemas

### Scanner não funciona:
1. Verifique se a câmera está sendo usada por outro aplicativo
2. Permita o acesso à câmera no navegador
3. Use a entrada manual como alternativa

### Erro ao instalar dependências:
```bash
# Atualize o pip
pip install --upgrade pip

# Instale as dependências uma por uma se necessário
pip install fastapi uvicorn sqlalchemy qrcode pillow
```

### Banco de dados não criado:
- Execute o sistema uma vez para criar o banco automaticamente
- Verifique as permissões de escrita na pasta do projeto

## 📈 Próximas Funcionalidades

- [ ] Autenticação de usuários
- [ ] Notificações por email/SMS
- [ ] Integração com GPS
- [ ] App mobile nativo
- [ ] Backup automático
- [ ] Relatórios em PDF
- [ ] Múltiplos transportes
- [ ] Histórico de faltas

## 🤝 Contribuição

Contribuições são bem-vindas! Para contribuir:

1. Faça um fork do projeto
2. Crie uma branch para sua feature
3. Commit suas mudanças
4. Push para a branch
5. Abra um Pull Request

## 📄 Licença

Este projeto está sob a licença MIT. Veja o arquivo LICENSE para mais detalhes.

## 📞 Suporte

Para suporte ou dúvidas:
- Abra uma issue no repositório
- Entre em contato via email
- Consulte a documentação da API em `/docs` (quando o servidor estiver rodando)

---

**Desenvolvido com ❤️ para facilitar o controle de presença escolar**
