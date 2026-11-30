# Cartão de Vacinação

Projeto de gerenciamento de cartão de vacinação feito com Django (API REST) e React + TypeScript, rodando em containers Docker.

## Funcionalidades

- **Autenticação:** criação de conta, login com token `access` e renovação via `refresh`, protegendo todos os endpoints da API.
- **Vacinas:** cadastro, listagem, atualização e exclusão de vacinas (nome único + identificador `UUID`).
- **Pessoas (`Usuario`):** cadastro, listagem, atualização e remoção de pessoas (nome + número de identificação único). Ao remover uma pessoa, seu cartão e todos os registros de vacinação associados são excluídos automaticamente em cascata.
- **Vacinações:** registro e exclusão de vacinações associadas a uma pessoa e vacina, com validação automática de doses e data.
- **Cartão de Vacinação:** consulta consolidada por pessoa com nome da vacina, dose aplicada e data de aplicação.
- **Interface Web:** aplicação SPA em React + TypeScript integrada à API REST.
- **Documentação Interativa:** Swagger UI gerado automaticamente com OpenAPI (`drf-spectacular`).

## Tecnologias Utilizadas

- **Backend:** Python 3.12+, Django 6, Django REST Framework, `djangorestframework-simplejwt`, `drf-spectacular`, `django-cors-headers`, gerenciado com [uv](https://docs.astral.sh/uv/)
- **Qualidade (Backend):** `pytest`, `pytest-django`, `ruff`
- **Frontend:** React 19, TypeScript, Vite, Axios
- **Qualidade (Frontend):** `oxlint`, TypeScript (`tsc`)
- **Infraestrutura:** Docker e Docker Compose

## Estrutura do Projeto

```text
.
├── backend/
│   ├── config/          # Configurações Django, rotas principais e autenticação JWT
│   ├── usuario/         # Entidade Pessoa (Usuario), cartão e exclusão em cascata
│   ├── vacina/          # Entidade Vacina
│   ├── vacinacao/       # Entidade Vacinacao, enum Dose e regras de validação
│   ├── conftest.py      # Fixtures compartilhadas de testes
│   ├── tests.py         # Testes de autenticação JWT
│   ├── Dockerfile
│   └── pyproject.toml
├── frontend/
│   ├── src/
│   │   ├── components/  # LoginSection, UsuariosSection, VacinasSection, CartaoVacinacaoSection
│   │   ├── services/    # Cliente Axios, interceptor JWT e tratamento de erros do DRF
│   │   ├── types/       # Tipagens TypeScript da API
│   │   └── utils/       # Opções de doses
│   └── Dockerfile
└── docker-compose.yml
```

## Pré-requisitos

- **Com Docker (recomendado):** Docker e Docker Compose
- **Sem Docker (local):** Python 3.12+, `uv`, Node.js 20+ e `npm`

## Como rodar com Docker

1. **Clone o repositório:**
   ```bash
   git clone https://github.com/Sadao-san/Desafio_Cartao_Vacinacao.git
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
   - **Frontend:** `http://localhost:5173` *(é possível criar uma conta diretamente na tela inicial)*
   - **Swagger (Documentação da API):** `http://localhost:8000/api/docs/`
   - **Schema OpenAPI:** `http://localhost:8000/api/schema/`
   - **Django Admin:** `http://localhost:8000/admin/`

## Como rodar localmente (sem Docker)

### Backend
```bash
cd backend
cp .env.example .env   # PowerShell: Copy-Item .env.example .env
uv sync
uv run python manage.py migrate
uv run python manage.py runserver
```

### Frontend
```bash
cd frontend
cp .env.example .env   # PowerShell: Copy-Item .env.example .env
npm install
npm run dev
```

## Rotas da API REST

Todas as rotas abaixo (exceto `/api/auth/*`, `/api/schema/` e `/api/docs/`) exigem o cabeçalho `Authorization: Bearer <access_token>`.

### Autenticação
| Método | Endpoint | Descrição |
|---|---|---|
| `POST` | `/api/auth/register/` | Cria uma conta de acesso (`username`, `password`) |
| `POST` | `/api/auth/token/` | Autentica e retorna tokens `access` e `refresh` |
| `POST` | `/api/auth/token/refresh/` | Gera um novo token `access` a partir do `refresh` |

### Vacinas
| Método | Endpoint | Descrição |
|---|---|---|
| `GET` | `/api/vacinas/` | Lista todas as vacinas |
| `POST` | `/api/vacinas/` | Cadastra uma nova vacina |
| `GET` | `/api/vacinas/{id}/` | Detalha uma vacina |
| `PUT` / `PATCH` | `/api/vacinas/{id}/` | Atualiza uma vacina |
| `DELETE` | `/api/vacinas/{id}/` | Remove uma vacina |

### Pessoas (`usuarios`) e Cartão de Vacinação
| Método | Endpoint | Descrição |
|---|---|---|
| `GET` | `/api/usuarios/` | Lista todas as pessoas |
| `POST` | `/api/usuarios/` | Cadastra uma nova pessoa |
| `GET` | `/api/usuarios/{id}/` | Detalha uma pessoa |
| `PUT` / `PATCH` | `/api/usuarios/{id}/` | Atualiza uma pessoa |
| `DELETE` | `/api/usuarios/{id}/` | Remove a pessoa e todo o seu cartão em cascata |
| `GET` | `/api/usuarios/{id}/cartao/` | Consulta o cartão de vacinação completo da pessoa |

### Vacinações
| Método | Endpoint | Descrição |
|---|---|---|
| `GET` | `/api/vacinacoes/` | Lista todos os registros de vacinação |
| `POST` | `/api/vacinacoes/` | Registra uma vacinação (com validação de dose) |
| `GET` | `/api/vacinacoes/{id}/` | Detalha um registro de vacinação |
| `PUT` / `PATCH` | `/api/vacinacoes/{id}/` | Atualiza um registro de vacinação |
| `DELETE` | `/api/vacinacoes/{id}/` | Exclui um registro específico de vacinação |

## Exemplos de Chamadas (`curl`)

### 1. Criar conta e obter token JWT
```bash
curl -X POST http://localhost:8000/api/auth/register/ \
  -H "Content-Type: application/json" \
  -d '{"username": "admin_teste", "password": "senha123"}'

curl -X POST http://localhost:8000/api/auth/token/ \
  -H "Content-Type: application/json" \
  -d '{"username": "admin_teste", "password": "senha123"}'
```

### 2. Cadastrar uma vacina
```bash
curl -X POST http://localhost:8000/api/vacinas/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer <ACCESS_TOKEN>" \
  -d '{"nome": "COVID-19"}'
```
**Resposta (`201 Created`):**
```json
{
  "id": "550e8400-e29b-41d4-a716-446655440000",
  "nome": "COVID-19"
}
```

### 3. Cadastrar uma pessoa
```bash
curl -X POST http://localhost:8000/api/usuarios/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer <ACCESS_TOKEN>" \
  -d '{"nome": "Maria Silva", "numero_identificacao": "12345678900"}'
```

### 4. Registrar uma vacinação
```bash
curl -X POST http://localhost:8000/api/vacinacoes/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer <ACCESS_TOKEN>" \
  -d '{
    "usuario": "<UUID_DO_USUARIO>",
    "vacina": "<UUID_DA_VACINA>",
    "data_aplicacao": "2026-11-30",
    "dose": "1_DOSE"
  }'
```
**Valores aceitos para `dose`:** `1_DOSE`, `2_DOSE`, `3_DOSE`, `1_REFORCO`, `2_REFORCO`, `DOSE_UNICA`.

### 5. Consultar o cartão de vacinação de uma pessoa
```bash
curl -X GET http://localhost:8000/api/usuarios/<UUID_DO_USUARIO>/cartao/ \
  -H "Authorization: Bearer <ACCESS_TOKEN>"
```
**Resposta (`200 OK`):**
```json
{
  "usuario": {
    "id": "<UUID_DO_USUARIO>",
    "nome": "Maria Silva",
    "numero_identificacao": "12345678900"
  },
  "vacinacoes": [
    {
      "id": "<UUID_DA_VACINACAO>",
      "usuario": "<UUID_DO_USUARIO>",
      "vacina": "<UUID_DA_VACINA>",
      "vacina_nome": "COVID-19",
      "data_aplicacao": "2026-11-30",
      "dose": "1_DOSE",
      "dose_display": "1ª Dose"
    }
  ]
}
```

### 6. Excluir registro específico ou remover pessoa (cascata)
```bash
# Excluir apenas um registro de vacinação (204 No Content)
curl -X DELETE http://localhost:8000/api/vacinacoes/<UUID_DA_VACINACAO>/ \
  -H "Authorization: Bearer <ACCESS_TOKEN>"

# Remover a pessoa e todos os registros do seu cartão (204 No Content)
curl -X DELETE http://localhost:8000/api/usuarios/<UUID_DO_USUARIO>/ \
  -H "Authorization: Bearer <ACCESS_TOKEN>"
```

## Regras de Validação de Doses

As validações são aplicadas na camada de serializer (`VacinacaoSerializer`) e reforçadas no banco por `UniqueConstraint(usuario, vacina, dose)`:

1. **Doses permitidas:** apenas os valores definidos no enum `Dose` (`1ª Dose`, `2ª Dose`, `3ª Dose`, `1º Reforço`, `2º Reforço`, `Dose Única`).
2. **Sem duplicidade:** uma pessoa não pode receber a mesma dose da mesma vacina duas vezes.
3. **Exclusividade de Dose Única:** uma vacina marcada como `Dose Única` não aceita outras doses, e não é possível registrar `Dose Única` se já houver outra dose registrada para aquela vacina.
4. **Ordem sequencial (pré-requisitos):**
   - `2ª Dose` exige `1ª Dose` prévia.
   - `3ª Dose` exige `2ª Dose` prévia.
   - `1º Reforço` exige ao menos `1ª Dose` prévia (compatível com esquemas de 1, 2 ou 3 doses).
   - `2º Reforço` exige `1º Reforço` prévio.
5. **Data de aplicação:** não permite datas futuras (usando `timezone.localdate()` em `America/Sao_Paulo`).

## Testes e Qualidade de Código

Com os containers rodando:

```bash
# Testes automatizados do Backend (22 testes cobrindo CRUD, cascata, regras de dose e JWT)
docker compose exec backend pytest -v

# Linter do Backend
docker compose exec backend ruff check .

# Linter e verificação de build TypeScript do Frontend
docker compose exec frontend npm run lint
docker compose exec frontend npm run build
```

## Decisões Arquiteturais

- **Separação de domínio em apps Django (`vacina`, `usuario`, `vacinacao`):** o `User` nativo do Django em `config/auth.py` foi usado para autenticação da API, os demais apps possuem viewset, serializer, model e test.
- **Uso de `UUIDField` como chave primária:** buscando evitar número sequencial `id`, foi utilizado UUID como identificador único.
- **Unicidade real de pessoa (`numero_identificacao`):** além do `id` gerado com `UUID`, dois usuários não podem ter o mesmo `numero_identificacao`.
- **Integridade referencial em cascata (`on_delete=models.CASCADE`):** caso uma pessoa seja removida do banco, todos os registros dela serão excluídos.
- **Performance de consultas (`select_related`):** aplicado nas consultas de vacinações e cartão com o intuito de evitar possíveis queries pesadas (N+1).
- **Ambiente Docker reprodutível com `uv`:** uso de `UV_PROJECT_ENVIRONMENT=/opt/venv` no `Dockerfile` do backend e volume `/app/node_modules` no frontend, evitando conflitos entre dependências locais e do container Linux.
- **Localização `pt-br` e `America/Sao_Paulo`:** padroniza mensagens de erro da API em português e fuso horário para o UTC-3.
- **Armazenamento de autenticação no `localStorage`:** por questões de tempo foi utilizado localStorage para armazenamento da sessão do usuário. Idealmente seria bom fazer por meio de cookie, ficando, assim, como possível melhoria de projeto.