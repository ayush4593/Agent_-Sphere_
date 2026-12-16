# Test plan

Current automated checks:
- API health endpoint
- protected API rejects unauthenticated requests

Recommended next tests for the complete assessment:
- signup validation, duplicate account, login failure and password hash
- tenant A cannot access tenant B agents/documents/executions
- owner/builder/operator/auditor permission matrix
- agent CRUD and prompt version increments
- upload extension/size and extraction failure cases
- execution usage cap, bounded steps and idempotency
- sensitive request approval lifecycle
- provider timeout/fallback and malformed model output
- frontend form validation and Playwright user journey
