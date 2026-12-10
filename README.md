# 🌐 ULTIMATE API HUB v2.0

A full-stack API dashboard, fixed-endpoint testing playground, configuration-status view, and Python client for public APIs and official provider integrations.

**Stack:** FastAPI backend · HTML/CSS/JavaScript dashboard · Python SDK · pytest tests.

> API access is provider-controlled. Free endpoints work without keys. Other integrations require your own API keys, OAuth tokens, app approval, scopes, and/or paid plans. This project never bundles private credentials.

## Features

### Working without API keys
- Open-Meteo current weather
- Frankfurter currency rates
- ipify public IP lookup
- Open Library book search
- GitHub public user profiles
- JSONPlaceholder demo posts
- NVD CVE database search (NIST public API; optional API key)

### Working after adding your own provider credentials
- YouTube video search
- X recent post search
- Spotify catalog search (client credentials)
- Gemini text generation
- NewsAPI search
- RAWG game search
- VirusTotal URL report lookup
- AbuseIPDB IP reputation check
- Instagram Graph profile
- Facebook Graph profile
- TikTok user profile (approved access token/scopes)
- Reddit search (OAuth app)
- Telegram bot identity
- Discord bot identity

Provider APIs can change; check each provider's current documentation and eligibility before use. Meta/Instagram and TikTok integrations require approved app access and valid scopes. Some endpoints may be unavailable for personal accounts or in certain regions.

## Quick start

Requirements: Python 3.10+.

### 1. Create and activate a virtual environment

```bash
python -m venv .venv
# Windows PowerShell
.venv\Scripts\Activate.ps1
# macOS/Linux
source .venv/bin/activate
```

### 2. Install dependencies

```bash
pip install -r backend/requirements.txt
```

### 3. Configure secrets

Copy backend/.env.example to backend/.env. On Windows PowerShell:

```powershell
Copy-Item backend/.env.example backend/.env
```

On macOS/Linux:

```bash
cp backend/.env.example backend/.env
```

Open backend/.env and add only the keys for providers you intend to use. **Never put secrets in frontend files, GitHub Pages, commits, screenshots, or public issues.** The backend reads secrets from environment variables. The .gitignore excludes .env files.

### 4. Start the API server

```bash
python backend/run.py
```

Open:
- Dashboard: http://127.0.0.1:8000
- Interactive API docs: http://127.0.0.1:8000/docs
- Health: http://127.0.0.1:8000/health
- Catalog: http://127.0.0.1:8000/api/catalog
- Credential configuration status: http://127.0.0.1:8000/api/status

### 5. Run tests

```bash
pytest
```

Tests validate health, catalog shape, input validation and missing-key behavior. Provider calls require internet access and are not run in unit tests.

## Dashboard v2.0\n\n- Search the integration catalog and filter by Social, AI, Cybersecurity, and Other.\n- Configuration status labels distinguish free/no-key integrations, missing credentials, and configured credentials. This is **not** a live uptime monitor and does not verify that upstream calls will succeed.\n- The playground selects from a fixed list of this project's endpoints; it does not fetch arbitrary URLs.\n\n## Use from any device

The API runs on a **server**, so Android, iPhone/iPad, Windows, macOS, Linux, tablets and browser-based clients all call the same HTTPS API URL. You do not need to install the backend separately on every device.

### Local network testing (same Wi-Fi)

1. Start the backend on the computer with `python backend/run.py`.
2. Find that computer's private LAN IP address (for example, `192.168.1.20`).
3. On another device connected to the same Wi-Fi, open `http://192.168.1.20:8000`.
4. If the page does not open, allow Python/Uvicorn through the computer firewall for private networks and confirm both devices are on the same Wi-Fi.
5. The dashboard automatically uses the server address it was opened from. If you host the dashboard separately, enter the backend's reachable URL in **Backend URL**.

Do not use `127.0.0.1` or `localhost` on a phone to reach a backend running on your computer: those addresses point to the phone itself.

### Internet access

For access outside your home Wi-Fi, deploy the backend to a public Python host or VPS and put it behind HTTPS. Then open that same HTTPS dashboard/API URL on each device. Keep provider keys only in the server's environment variables. Never expose the development server directly to the public internet.

### CORS

For a single-host deployment where the dashboard and API share the same origin, no extra CORS setup is needed. For a separately hosted frontend, set `CORS_ORIGINS` to its exact origin(s), comma-separated, for example:

```env
CORS_ORIGINS=https://your-frontend.example,https://www.your-frontend.example
```

`CORS_ORIGINS=*` is convenient for testing public, non-cookie API clients, but restrict it to trusted frontend origins for production. CORS is a browser rule; native mobile apps and command-line clients are not restricted by browser CORS.

### Device compatibility

- Android / iPhone / iPad: open the hosted HTTPS dashboard in a modern browser.
- Windows / macOS / Linux: use any modern browser or call the REST endpoints from your app.
- Android TV / other smart TVs: use the built-in browser if it supports modern JavaScript; some TV browsers may be limited.
- Any programming language/device: call the documented HTTP endpoints. Network reachability and provider permissions still apply.

This is a responsive web dashboard and REST API, not a native Android APK or iOS app. A device can reach it only while the server is running and reachable over the network.

## Python SDK

```python
from sdk.ultimate_api_hub import APIHub

hub = APIHub("http://127.0.0.1:8000")
print(hub.currency("USD", "INR"))
print(hub.weather(25.5941, 85.1376))
print(hub.github_user("torvalds"))
```

## API endpoints

| Endpoint | Auth | Description |
|---|---|---|
| GET /api/weather?latitude=25.59&longitude=85.13 | None | Current weather |
| GET /api/currency?base=USD&symbols=INR | None | Exchange rates |
| GET /api/ip | None | Server outbound IP |
| GET /api/books?q=python | None | Book search |
| GET /api/github/user/{username} | None for public profiles | GitHub profile |
| GET /api/demo/posts | None | Demo posts |
| GET /api/youtube/search?q=python | YouTube key | Video search |
| GET /api/x/search?q=python | X bearer token | Recent posts |
| GET /api/spotify/search?q=lofi | Spotify client credentials | Catalog search |
| POST /api/ai/generate | Gemini key | Text generation |
| POST /api/ai/openai | OpenAI key | Responses API text generation |
| POST /api/ai/huggingface?model=owner/model | Hugging Face token | Model inference |
| GET /api/security/shodan/host/{ip} | Shodan key | Host information lookup |
| GET /api/security/nvd/cves?keyword=OpenSSL | None (optional NVD key) | NIST vulnerability search |
| GET /api/news?q=technology | NewsAPI key | News search |
| GET /api/games/search?q=minecraft | RAWG key | Game search |
| GET /api/security/virustotal/url?url=https://example.com | VirusTotal key | URL report lookup |
| GET /api/security/abuseipdb/check?ip=8.8.8.8 | AbuseIPDB key | IP reputation |
| GET /api/instagram/me | Meta token + IG user ID | Instagram account profile |
| GET /api/facebook/me | Meta token | Facebook profile |
| GET /api/tiktok/me | TikTok token/scopes | TikTok user profile |
| GET /api/reddit/search?q=python | Reddit OAuth app | Reddit search |
| GET /api/telegram/me | Telegram bot token | Bot identity |
| GET /api/discord/me | Discord bot token | Bot identity |

## Security model

- Keys stay server-side in backend/.env; frontend never receives them.
- No API key is hard-coded in source.
- CORS defaults to local development origins; set CORS_ORIGINS for your deployment.
- Inputs are validated and upstream requests have timeouts.
- Upstream error bodies are not forwarded to clients.
- No arbitrary URL proxy or public downloader endpoint is exposed (SSRF and access-control risk).
- Do not expose this development server publicly without adding authentication, rate limiting, HTTPS, logging controls, and deployment hardening.

## Media downloaders and Free Fire

Tools such as yt-dlp, Cobalt and gallery-dl are independent projects, not universal official APIs. Use them locally only for content you own or are authorized to download; respect copyright, platform terms and DRM. This service does not bypass private-account access or DRM.

Garena does not document a generally available public Free Fire UID lookup API in this starter project. We do not fabricate endpoints or ask for game passwords, OTPs, cookies or login tokens.

## A–Z API directory

The repository includes a curated catalog of **140 API providers/services** across AI/ML, social media, cybersecurity, finance, maps, weather, games, media, education, science, government data, productivity, cloud, payments, communication and utilities.

- [Browse the A–Z API directory](API_DIRECTORY.md)
- [Machine-readable API catalog](api-database/apis.json)

**Directory vs integration:** catalog inclusion does not mean an endpoint is already implemented or verified. The live backend integrations are the ones listed in the API endpoints table and `/api/catalog`. Directory-only providers still need implementation, credentials, provider approval where required, tests and live verification.

## Provider documentation

- YouTube: https://developers.google.com/youtube/v3
- Meta/Instagram: https://developers.facebook.com/docs/instagram-platform/
- TikTok: https://developers.tiktok.com/
- X: https://developer.x.com/en/docs
- Reddit: https://www.reddit.com/dev/api/
- Discord: https://discord.com/developers/docs/intro
- Telegram: https://core.telegram.org/bots/api
- Spotify: https://developer.spotify.com/documentation/web-api
- Gemini: https://ai.google.dev/gemini-api/docs
- VirusTotal: https://docs.virustotal.com/reference/overview
- AbuseIPDB: https://docs.abuseipdb.com/

## Project structure

```text
backend/       FastAPI service, requirements, environment template
frontend/      Browser dashboard
sdk/           Python client
tests/         Automated tests
api-database/  API catalog data
categories/    Provider reference notes
```

## License

MIT. See LICENSE.
