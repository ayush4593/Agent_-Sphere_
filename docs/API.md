# API overview

Base URL: `http://localhost:4000/api`

All routes except health, signup and login require `Authorization: Bearer <JWT>`.

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/health` | Health check |
| POST | `/auth/signup` | Create organization + owner |
| POST | `/auth/login` | Login |
| GET | `/auth/me` | Current account |
| GET/POST | `/agents` | List/create agents |
| PUT/DELETE | `/agents/:id` | Update/delete agent |
| GET | `/agents/:id/prompts` | Prompt versions |
| GET/POST | `/tools` | List/register tools |
| PATCH/DELETE | `/tools/:id` | Enable/disable/delete |
| GET/POST | `/knowledge` | List/upload knowledge |
| DELETE | `/knowledge/:id` | Delete source |
| GET/POST | `/executions` | List/create execution |
| GET | `/approvals` | Pending approvals |
| PATCH | `/approvals/:id` | Approve/reject |
| GET | `/usage` | Usage and plan |
| POST | `/billing/plan` | Simulate plan change |
| GET | `/audit` | Audit events |

Validation errors return HTTP 400 with a safe error message. Missing/invalid JWT returns 401. Cross-tenant resource IDs return 404.
