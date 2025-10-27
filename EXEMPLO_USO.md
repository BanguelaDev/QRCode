# Exemplo de Uso do Sistema de Presença QR Code

## 🚀 Como Executar

### Windows:
1. Duplo clique em `iniciar.bat`
2. Aguarde a instalação das dependências
3. O sistema abrirá automaticamente em http://localhost:8000

### Linux/Mac:
1. Execute no terminal: `./iniciar.sh`
2. Aguarde a instalação das dependências
3. Acesse http://localhost:8000 no navegador

### Manual:
```bash
pip install -r requirements.txt
python main.py
```

## 📱 Fluxo de Uso Completo

### 1. Cadastrar Alunos
- Acesse a página inicial
- Clique em "Cadastrar Aluno"
- Preencha:
  - Nome: João Silva
  - Matrícula: 2024001
- Clique em "Cadastrar"
- O sistema gerará um QR Code único automaticamente

### 2. Imprimir QR Codes
- Clique em "Ver Alunos"
- Para cada aluno, clique em "Ver QR Code"
- Imprima o QR Code gerado
- Cole em um cartão ou crachá para o aluno

### 3. Registrar Presenças
- Acesse a página "Scanner"
- Clique em "Iniciar Scanner"
- Aponte a câmera para o QR Code do aluno
- A presença será registrada automaticamente
- Ou use a entrada manual digitando o código QR

### 4. Visualizar Relatórios
- Acesse o "Dashboard"
- Veja estatísticas em tempo real:
  - Total de alunos
  - Presenças hoje
  - Presenças da semana
  - Taxa de presença
- Use filtros de data para relatórios específicos

## 🔧 Funcionalidades Principais

### Backend (FastAPI):
- ✅ API REST completa
- ✅ Banco de dados SQLite
- ✅ Geração automática de QR Codes
- ✅ Validação de presença única por dia
- ✅ Relatórios e estatísticas
- ✅ Documentação automática em /docs

### Frontend:
- ✅ Interface responsiva (mobile/desktop)
- ✅ Scanner QR Code com câmera
- ✅ Entrada manual de códigos
- ✅ Dashboard com gráficos
- ✅ Relatórios detalhados
- ✅ Design moderno e intuitivo

### Segurança:
- ✅ QR Codes únicos e não previsíveis
- ✅ Validação de dados
- ✅ Prevenção de presenças duplicadas
- ✅ Interface segura

## 📊 Exemplo de Dados

### Aluno Cadastrado:
```json
{
  "id": 1,
  "nome": "João Silva",
  "matricula": "2024001",
  "qr_code": "a1b2c3d4-e5f6-7890-abcd-ef1234567890",
  "ativo": true,
  "data_criacao": "2024-01-15T10:30:00"
}
```

### Presença Registrada:
```json
{
  "id": 1,
  "aluno_id": 1,
  "aluno_nome": "João Silva",
  "data_hora": "2024-01-15T08:15:00",
  "localizacao": "Ponto A",
  "tipo_transporte": "Van"
}
```

## 🎯 Casos de Uso

### Escola com Transporte Escolar:
1. Cadastre todos os alunos
2. Imprima os QR Codes
3. Motorista escaneia na entrada da van
4. Direção acompanha relatórios diários

### Empresa com Controle de Acesso:
1. Cadastre funcionários
2. QR Codes em crachás
3. Portaria escaneia na entrada
4. RH acompanha frequência

### Eventos e Conferências:
1. Cadastre participantes
2. QR Codes em credenciais
3. Controle de entrada
4. Relatórios de participação

## 🔍 Troubleshooting

### Scanner não funciona:
- Verifique permissões da câmera
- Use entrada manual
- Teste em navegador diferente

### Erro de dependências:
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### Banco não criado:
- Execute o sistema uma vez
- Verifique permissões de escrita

## 📈 Próximos Passos

1. **Teste o sistema** com alguns alunos de exemplo
2. **Personalize** as cores e logo nas páginas
3. **Configure** a porta se necessário
4. **Backup** regular do banco de dados
5. **Treine** os usuários no uso do scanner

## 🎉 Sistema Pronto!

Seu sistema de presença QR Code está completo e funcional! 

- ✅ Backend robusto com FastAPI
- ✅ Interface moderna e responsiva  
- ✅ Scanner QR Code funcional
- ✅ Dashboard com relatórios
- ✅ Banco de dados SQLite
- ✅ Documentação completa

**Acesse http://localhost:8000 e comece a usar!**
