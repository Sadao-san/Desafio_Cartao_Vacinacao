# Cartão de Vacinação

Sistema para gerenciamento de cartão de vacinação (cadastro de pessoas, vacinas e registros de doses aplicadas).

> *(Descrição detalhada, regras de negócio e documentação das rotas da API serão adicionadas conforme o desenvolvimento avançar.)*

## Tecnologias

- **Backend:** Python 3.12+, Django, Django REST Framework, `drf-spectacular`, gerenciado com [uv](https://docs.astral.sh/uv/)
- **Frontend:** React, TypeScript, Vite
- **Infraestrutura:** Docker e Docker Compose

## Estrutura do Projeto

```text
.
├── backend/             # API REST em Django
├── frontend/            # Aplicação web em React + TypeScript + Vite
└── docker-compose.yml   # Orquestração dos containers
```

## Pré-requisitos

- **Com Docker (recomendado):** Docker e Docker Compose
- **Sem Docker (local):** Python 3.12+, `uv`, Node.js e `npm`

---

## Como rodar com Docker

1. **Clone o repositório:**
   ```bash
   git clone <URL_DO_REPOSITORIO>
   cd Desafio_Cartao_Vacinacao
   ```

2. **Configure as variáveis de ambiente:**
   Crie os arquivos `.env` a partir dos exemplos:

   - Linux/macOS:
     ```bash
     cp backend/.env.example backend/.env
     cp frontend/.env.example frontend/.env
     ```
   - Windows (PowerShell):
     ```powershell
     Copy-Item backend\.env.example backend\.env
     Copy-Item frontend\.env.example frontend\.env
     ```

3. **Suba os containers:**
   ```bash
   docker compose up --build
   ```

4. **Execute as migrações do banco de dados** (em outro terminal):
   ```bash
   docker compose exec backend python manage.py migrate
   ```

5. **Acesse a aplicação:**
   - Frontend: `http://localhost:5173`
   - Backend: `http://localhost:8000`

---

## Como rodar localmente (sem Docker)

### Backend
```bash
cd backend
cp .env.example .env   # no PowerShell: Copy-Item .env.example .env
uv sync
uv run python manage.py migrate
uv run python manage.py runserver
```

### Frontend
```bash
cd frontend
cp .env.example .env   # no PowerShell: Copy-Item .env.example .env
npm install
npm run dev
```

---

## Próximas seções (em construção)

- [ ] Documentação da API e exemplos de chamadas
- [ ] Como executar os testes automatizados
- [ ] Decisões arquiteturais