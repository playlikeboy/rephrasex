# Security Policy

Please report security vulnerabilities privately to the repository maintainers rather than opening a public issue with exploit details.

The initial API accepts text supplied in the request body and does not fetch arbitrary URLs. Keep it that way unless a future ingestion feature includes URL allowlists, DNS/IP validation, redirect checks, timeouts, response-size limits and private-network blocking to mitigate SSRF.

Do not commit API keys, credentials, personal data or unpublished source documents.
