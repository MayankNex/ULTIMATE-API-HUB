# Security Policy

## Secrets

Do not commit real API keys, access tokens, OAuth secrets, cookies, passwords, or private certificates. Use environment variables and local .env files.

If a secret is exposed:
1. Revoke or rotate it with the provider immediately.
2. Remove it from the repository history where appropriate.
3. Review provider usage logs for unexpected activity.

## Reporting

Report security issues privately to the repository maintainer rather than publishing exploitable details in an issue.
