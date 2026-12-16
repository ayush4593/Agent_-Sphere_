# Architecture and data ownership

```text
Browser (React + TypeScript)
        |
        | JSON REST / multipart upload + JWT
        v
Node.js + Express API  -----> SQLite (local system of record)
        |
        | optional document extraction request
        v
Python FastAPI document service
```

## Boundaries
- React owns presentation and client interaction state only.
- Express owns authentication, tenant authorization, agents, prompt versions, tools, document metadata, executions, approvals, usage, billing simulation and audit records.
- SQLite is the local development system of record. Tables carry `orgId`; all tenant-owned reads/writes are scoped to the verified JWT organization.
- FastAPI owns document text extraction and chunk segmentation. It does not own tenant records.

## Deliberate local-development choices
The assessment brief asks for PostgreSQL, Redis, Next.js and Docker. This requested no-Docker version uses SQLite and Vite React to keep setup lightweight and reproducible on a learner machine. Replace SQLite with PostgreSQL and add migrations before production. Redis/BullMQ, vector storage and a real model gateway are extension points, not falsely represented as complete integrations.

## Security controls in this MVP
- bcrypt password hashes
- signed JWT with expiration
- organization-scoped SQL queries
- Zod server-side validation
- upload size/type checks
- Helmet headers, CORS allowlist and API rate limiting
- sensitive-looking agent requests create a human approval item
- secrets supplied through environment variables

## Production hardening still required
HTTPS/reverse proxy, secure refresh-token rotation and revocation, stronger RBAC, encrypted provider-secret vault, malware scanning, signed webhooks, durable job queue, PostgreSQL backup/restore, vector-store isolation, observability/metrics, real provider timeout/retry/fallback, CI/CD and external security review.
