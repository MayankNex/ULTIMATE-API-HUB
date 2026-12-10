# 🌐 ULTIMATE API HUB

A curated directory of APIs, developer tools, and open-source integrations across AI, cybersecurity, social media, media downloading, gaming, finance, maps, weather, education, and more.

> **Security first:** This repository does not publish private API keys. Use your own keys in environment variables. Never commit .env files, tokens, cookies, session IDs, or passwords.

## Contents

- [Social Media & Platforms](#-social-media--platforms)
- [Media Downloading](#-media-downloading)
- [Free Fire & Gaming](#-free-fire--gaming)
- [AI & Machine Learning](#-ai--machine-learning)
- [Cybersecurity & Networking](#-cybersecurity--networking)
- [Other API categories](#-other-api-categories)
- [Using API keys safely](#-using-api-keys-safely)
- [Contributing](#-contributing)

## 📱 Social Media & Platforms

| Platform | Developer resource | Access |
|---|---|---|
| YouTube | https://developers.google.com/youtube/v3 | Official API; Google project/key and quota |
| Instagram | https://developers.facebook.com/docs/instagram-platform/ | Official Meta API; permissions and eligible account required |
| Facebook | https://developers.facebook.com/docs/graph-api/ | Official Meta API; access tokens and permissions |
| TikTok | https://developers.tiktok.com/ | Official APIs; product-specific approval/scopes |
| X | https://developer.x.com/en/docs | Official API; plan and access restrictions apply |
| Reddit | https://www.reddit.com/dev/api/ | Official API; OAuth and current policy/limits apply |
| Discord | https://discord.com/developers/docs/intro | Official API; bot token where applicable |
| Telegram | https://core.telegram.org/bots/api | Official Bot API; bot token |

Official platform APIs generally do **not** provide unrestricted downloading of arbitrary private or copyrighted media. Respect platform terms, privacy, copyright, and creator permissions.

## ⬇️ Media Downloading

| Project | What it does | Link |
|---|---|---|
| yt-dlp | Open-source command-line media downloader supporting many sites | https://github.com/yt-dlp/yt-dlp |
| Cobalt | Open-source media downloader project; deployment/API availability depends on instance | https://github.com/imputnet/cobalt |
| gallery-dl | Command-line downloader for supported image/gallery sites | https://github.com/mikf/gallery-dl |
| lux | Fast and simple video downloader | https://github.com/iawia002/lux |

These are tools/projects, not guaranteed official APIs for every platform. Use only for content you own, have permission to download, or are otherwise legally allowed to save. Do not bypass DRM, paywalls, access controls, or private-account restrictions.

## 🎮 Free Fire & Gaming

### Free Fire

Garena does not provide a generally available, public, documented player-lookup API for arbitrary UID queries. This repository therefore does **not** claim that unofficial UID lookup endpoints are official or guaranteed to work.

Useful official starting points:
- Garena: https://www.garena.com/
- Free Fire: https://ff.garena.com/
- Free Fire support: https://ffsupport.garena.com/

Possible data modules to add only when a legitimate, documented source is found:
- Public player profile/statistics (if officially supported in the relevant region)
- Events and announcements
- Esports/news
- Leaderboards (official source required)

Avoid endpoints that request account passwords, OTPs, session cookies, or game login tokens. Never use APIs promising free diamonds, account access, or credential-based UID lookups.

### Other gaming APIs

| API | Focus | Link |
|---|---|---|
| RAWG | Video game database | https://rawg.io/apidocs |
| IGDB | Video game database | https://api-docs.igdb.com/ |
| Steamworks Web API | Steam app/player data subject to access rules | https://partner.steamgames.com/doc/webapi |
| Minecraft Services | Official Minecraft services documentation | https://learn.microsoft.com/en-us/minecraft/ |

## 🤖 AI & Machine Learning

| API / project | Focus | Link |
|---|---|---|
| Hugging Face | Models, inference and datasets | https://huggingface.co/docs |
| Google Gemini | Generative AI | https://ai.google.dev/gemini-api/docs |
| OpenAI | Models and platform API | https://platform.openai.com/docs |
| Cohere | Language and retrieval APIs | https://docs.cohere.com/ |
| Ollama | Run models locally | https://ollama.com/ |

## 🛡️ Cybersecurity & Networking

| API / project | Focus | Link |
|---|---|---|
| NVD | Vulnerability data | https://nvd.nist.gov/developers/vulnerabilities |
| CISA KEV | Known exploited vulnerabilities catalog | https://www.cisa.gov/known-exploited-vulnerabilities-catalog |
| URLhaus | Malicious URL intelligence | https://urlhaus.abuse.ch/api/ |
| VirusTotal | File/URL threat intelligence; API limits apply | https://docs.virustotal.com/reference/overview |
| AbuseIPDB | IP abuse reports; API key required | https://docs.abuseipdb.com/ |
| Shodan | Internet-connected device search; API key/plan limits | https://developer.shodan.io/api |
| ipify | Public IP address lookup | https://www.ipify.org/ |

Use security APIs for defensive research, asset owners' systems, and authorized testing only.

## 🌦️ Other API Categories

| Category | API / resource | Link |
|---|---|---|
| Weather | Open-Meteo | https://open-meteo.com/en/docs |
| Maps | OpenStreetMap | https://wiki.openstreetmap.org/wiki/API |
| Maps | Mapbox | https://docs.mapbox.com/api/ |
| Finance | Frankfurter currency rates | https://www.frankfurter.app/docs/ |
| News | NewsAPI | https://newsapi.org/docs |
| Music | Spotify Web API | https://developer.spotify.com/documentation/web-api |
| Books | Open Library | https://openlibrary.org/developers/api |
| Education | Open Trivia DB | https://opentdb.com/api_config.php |
| Developer tools | GitHub REST API | https://docs.github.com/en/rest |
| Developer tools | JSONPlaceholder | https://jsonplaceholder.typicode.com/ |

## 🔐 Using API keys safely

1. Copy .env.example to .env.
2. Add your own credentials to .env.
3. Keep .env out of Git. This repository includes it in .gitignore.
4. Read each provider's pricing, quota, and terms before use.
5. Rotate any key that is accidentally exposed.

Example (Python):

```python
import os
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("EXAMPLE_API_KEY")

if not api_key:
    raise RuntimeError("Set EXAMPLE_API_KEY in your local .env file")
```

Install dotenv with pip install python-dotenv.

## 📂 Repository layout

```text
ULTIMATE-API-HUB/
├── README.md
├── LICENSE
├── CONTRIBUTING.md
├── SECURITY.md
├── .gitignore
├── .env.example
├── api-database/
│   └── apis.json
├── categories/
│   ├── ai-ml/
│   ├── cybersecurity/
│   ├── social-media/
│   ├── media-downloading/
│   └── gaming/
└── examples/
    └── python/
```

## 🤝 Contributing

See CONTRIBUTING.md. Please submit only legitimate, documented APIs and clearly label unofficial/community-maintained projects.

## ⚠️ Disclaimer

This is a community-curated learning directory, not an endorsement of every listed service. Availability, pricing, permissions, and terms can change. Verify details with the provider before integrating.
