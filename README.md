# AgentSphere — AI Operations Workspace

A responsive, local-first AI agent management dashboard built with React + TypeScript, Vite, Node.js/Express and SQLite. This version includes a refreshed visual system and working flows for account creation/sign-in, agent CRUD, demo executions, knowledge uploads, tool registry, human approvals, usage-plan simulation and audit history.

## Requirements
- Node.js 20 or newer
- npm 10 or newer
- Python 3.10+ only if you want the optional PDF/DOCX text-processing service

## Quick start (Windows PowerShell)
1. Extract the ZIP.
2. Open the extracted `AgentSphere` folder in VS Code.
3. Open Terminal and run:

```powershell
npm install
Copy-Item .env.example server/.env
npm run dev
```

4. Keep the terminal running. Open **http://localhost:5173**.
5. Create an account from the Sign up screen. Each account gets an isolated workspace.

The combined `npm run dev` command starts the API on port 4000 and the frontend on port 5173. If PowerShell says the `.env` file already exists, choose `N` to keep it.

## Alternative: separate terminals
API terminal:

```powershell
cd server
Copy-Item .env.example .env
npm install
npm run dev
```

Frontend terminal:

```powershell
cd client
npm install
npm run dev
```

## Optional document processor
The Node API works without this service. TXT/MD uploads can be handled directly; PDF/DOCX extraction uses the optional FastAPI service.

```powershell
cd python-service
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn main:app --reload --port 8000
```

## Tests and production build
From the project root:

```powershell
npm test --workspace server
npm run build
```

## Implemented demo modules
- Tenant-scoped signup/login with JWT authentication
- AI agent create, edit, delete and run
- Knowledge file upload/list/delete
- Tool register, enable/disable and delete
- Execution history and usage accounting
- Human approval queue for sensitive demo requests
- Plan selection simulation and audit events

## Important scope note
This is a demonstrable educational MVP, not a production AI SaaS deployment. Agent execution currently uses a clearly labelled safe demo provider; it does not call a live LLM. Billing is simulated. The data store is SQLite, not PostgreSQL. A production submission would still need the full assessment's additional infrastructure and evidence (for example real provider gateway, PostgreSQL migrations, Redis/job processing, comprehensive automated UI/security tests, deployment, monitoring and operational controls). Do not describe those integrations as completed until they are implemented and tested.
