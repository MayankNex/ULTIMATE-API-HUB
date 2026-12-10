# ULTIMATE API HUB — A–Z API Directory

A curated directory of **140 APIs and developer services** across AI, social media, cybersecurity, finance, maps, media, education, science, productivity, cloud, payments, utilities and more.

> **Important:** This is a discovery directory, not a claim that every provider is wired into the backend. Live integrations are listed in the project README and `/api/catalog`. Directory-only entries need their own implementation, credentials, provider approval and tests before use. Never paste private keys into frontend code or commit them to Git.

## Browse the machine-readable catalog

- [`api-database/apis.json`](api-database/apis.json) — structured provider records.
- [`README.md`](README.md) — installed integrations, setup and endpoint reference.
- [`backend/.env.example`](backend/.env.example) — environment-variable template.

## Categories

- `weather`
- `finance`
- `finance-crypto`
- `maps`
- `network-utilities`
- `cybersecurity`
- `developer-tools`
- `ai-ml`
- `translation`
- `social-media`
- `social-media-streaming`
- `music`
- `movies-tv`
- `anime-manga`
- `gaming`
- `books-education`
- `knowledge`
- `news`
- `news-tech`
- `science-space`
- `science`
- `science-environment`
- `science-biodiversity`
- `government-data`
- `government-data-india`
- `testing`
- `images-media`
- `productivity`
- `communication`
- `payments`
- `payments-india`
- `cloud-platform`
- `data-science`
- `environment`
- `currency`
- `utilities`
- `utilities-fun`

## Integration checklist

1. Read the provider's official documentation and terms.
2. Confirm the API is available for your region and account type.
3. Create credentials in the provider's own developer console when required.
4. Add secrets only to backend environment variables or a secret manager.
5. Implement a fixed, validated endpoint with timeouts and safe error handling.
6. Add mocked tests and document quotas, scopes, costs and limitations.
7. Verify a real request before marking the integration as live.

## Safety notes

- No fake API keys or fabricated endpoints.
- No bypassing private accounts, DRM, platform restrictions or payment controls.
- Media tools must respect copyright and provider terms.
- Financial, identity, location and messaging APIs need additional privacy and abuse controls.
- Never expose server-side API keys in browser JavaScript, public GitHub Pages, logs or screenshots.

## Directory records

Each JSON record includes provider name, category, authentication expectations, documentation URL and a note that inclusion in this directory does not itself mean a working backend integration.
