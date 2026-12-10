from __future__ import annotations

import base64
import os
import re
from pathlib import Path
from typing import Any
from urllib.parse import quote

import httpx
from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

APP_NAME = "ULTIMATE API HUB"
TIMEOUT = httpx.Timeout(20.0, connect=8.0)
USER_AGENT = "ultimate-api-hub/1.0 (https://github.com/MayankNex/ULTIMATE-API-HUB)"
FRONTEND_DIR = Path(__file__).resolve().parents[2] / "frontend"

app = FastAPI(title=APP_NAME, version="2.0.0", description="A secure multi-provider API hub.")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"] if "*" in [x.strip() for x in os.getenv("CORS_ORIGINS", "http://localhost:8000,http://127.0.0.1:8000").split(",")] else [x.strip() for x in os.getenv("CORS_ORIGINS", "http://localhost:8000,http://127.0.0.1:8000").split(",") if x.strip()],
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type", "Authorization"],
)
if FRONTEND_DIR.exists():
    app.mount("/assets", StaticFiles(directory=FRONTEND_DIR), name="assets")


class GenerateRequest(BaseModel):
    prompt: str = Field(min_length=1, max_length=8000)


def need_env(name: str) -> str:
    value = os.getenv(name, "").strip()
    if not value:
        raise HTTPException(503, detail=f"{name} is not configured. Add it to backend/.env and restart.")
    return value


async def request_json(method: str, url: str, **kwargs: Any) -> Any:
    headers = kwargs.pop("headers", {})
    headers.setdefault("User-Agent", USER_AGENT)
    try:
        async with httpx.AsyncClient(timeout=TIMEOUT, follow_redirects=False) as client:
            response = await client.request(method, url, headers=headers, **kwargs)
    except httpx.TimeoutException:
        raise HTTPException(504, detail="Upstream API timed out.")
    except httpx.HTTPError:
        raise HTTPException(502, detail="Could not connect to upstream API.")
    if response.status_code >= 400:
        raise HTTPException(response.status_code if response.status_code < 500 else 502,
                            detail=f"Upstream API returned HTTP {response.status_code}.")
    try:
        return response.json()
    except ValueError:
        raise HTTPException(502, detail="Upstream API returned invalid JSON.")


@app.get("/", include_in_schema=False)
async def dashboard():
    if not (FRONTEND_DIR / "index.html").exists():
        return {"name": APP_NAME, "docs": "/docs", "health": "/health"}
    return FileResponse(FRONTEND_DIR / "index.html")


@app.get("/health")
async def health():
    return {"status": "ok", "service": APP_NAME}


@app.get("/api/catalog")
async def catalog():
    return {
        "free": [
            {"id": "weather", "name": "Open-Meteo Weather", "endpoint": "/api/weather?latitude=25.5941&longitude=85.1376"},
            {"id": "currency", "name": "Frankfurter Currency", "endpoint": "/api/currency?base=USD&symbols=INR"},
            {"id": "ip", "name": "ipify Public IP", "endpoint": "/api/ip"},
            {"id": "books", "name": "Open Library Search", "endpoint": "/api/books?q=python"},
            {"id": "github", "name": "GitHub User", "endpoint": "/api/github/user/torvalds"},
            {"id": "placeholder", "name": "JSONPlaceholder Posts", "endpoint": "/api/demo/posts"},
        ],
        "key_required": [
            {"id": "youtube", "name": "YouTube Data API", "env": "YOUTUBE_API_KEY", "endpoint": "/api/youtube/search?q=python"},
            {"id": "x", "name": "X API", "env": "X_BEARER_TOKEN", "endpoint": "/api/x/search?q=python"},
            {"id": "spotify", "name": "Spotify Web API", "env": "SPOTIFY_CLIENT_ID, SPOTIFY_CLIENT_SECRET", "endpoint": "/api/spotify/search?q=lofi"},
            {"id": "gemini", "name": "Google Gemini", "env": "GEMINI_API_KEY", "endpoint": "POST /api/ai/generate"},
            {"id": "openai", "name": "OpenAI", "env": "OPENAI_API_KEY", "endpoint": "POST /api/ai/openai"},
            {"id": "huggingface", "name": "Hugging Face Inference", "env": "HUGGINGFACE_TOKEN", "endpoint": "POST /api/ai/huggingface?model=..."},
            {"id": "shodan", "name": "Shodan", "env": "SHODAN_API_KEY", "endpoint": "/api/security/shodan/host/8.8.8.8"},
            {"id": "news", "name": "NewsAPI", "env": "NEWSAPI_KEY", "endpoint": "/api/news?q=technology"},
            {"id": "virustotal", "name": "VirusTotal", "env": "VIRUSTOTAL_API_KEY", "endpoint": "/api/security/virustotal/url"},
            {"id": "abuseipdb", "name": "AbuseIPDB", "env": "ABUSEIPDB_API_KEY", "endpoint": "/api/security/abuseipdb/check?ip=8.8.8.8"},
            {"id": "rawg", "name": "RAWG Games", "env": "RAWG_API_KEY", "endpoint": "/api/games/search?q=minecraft"},
        ],
        "oauth_or_platform_approval": [
            {"id": "instagram", "name": "Instagram Graph API", "env": "META_ACCESS_TOKEN, INSTAGRAM_USER_ID"},
            {"id": "facebook", "name": "Facebook Graph API", "env": "META_ACCESS_TOKEN"},
            {"id": "tiktok", "name": "TikTok API", "env": "TIKTOK_ACCESS_TOKEN"},
            {"id": "reddit", "name": "Reddit API", "env": "REDDIT_CLIENT_ID, REDDIT_CLIENT_SECRET"},
            {"id": "telegram", "name": "Telegram Bot API", "env": "TELEGRAM_BOT_TOKEN"},
            {"id": "discord", "name": "Discord API", "env": "DISCORD_BOT_TOKEN"},
        ],
        "note": "Provider access, scopes, quotas, pricing and regional availability are controlled by each provider."
    }


@app.get("/api/weather")
async def weather(latitude: float = Query(..., ge=-90, le=90), longitude: float = Query(..., ge=-180, le=180)):
    return await request_json("GET", "https://api.open-meteo.com/v1/forecast",
        params={"latitude": latitude, "longitude": longitude, "current": "temperature_2m,relative_humidity_2m,apparent_temperature,precipitation,weather_code,wind_speed_10m"})


@app.get("/api/currency")
async def currency(base: str = Query("USD", min_length=3, max_length=3), symbols: str = Query("INR", min_length=3, max_length=64)):
    return await request_json("GET", "https://api.frankfurter.app/latest", params={"from": base.upper(), "to": symbols.upper()})


@app.get("/api/ip")
async def public_ip():
    return await request_json("GET", "https://api.ipify.org", params={"format": "json"})


@app.get("/api/books")
async def books(q: str = Query(..., min_length=1, max_length=120)):
    return await request_json("GET", "https://openlibrary.org/search.json", params={"q": q, "limit": 10})


@app.get("/api/github/user/{username}")
async def github_user(username: str):
    if not re.fullmatch(r"[A-Za-z0-9-]{1,39}", username):
        raise HTTPException(400, detail="Invalid GitHub username.")
    return await request_json("GET", f"https://api.github.com/users/{quote(username)}", headers={"Accept": "application/vnd.github+json"})


@app.get("/api/demo/posts")
async def demo_posts():
    return await request_json("GET", "https://jsonplaceholder.typicode.com/posts", params={"_limit": 10})


@app.get("/api/youtube/search")
async def youtube_search(q: str = Query(..., min_length=1, max_length=150)):
    key = need_env("YOUTUBE_API_KEY")
    return await request_json("GET", "https://www.googleapis.com/youtube/v3/search",
        params={"part": "snippet", "type": "video", "maxResults": 10, "q": q, "key": key})


@app.get("/api/x/search")
async def x_search(q: str = Query(..., min_length=1, max_length=280)):
    token = need_env("X_BEARER_TOKEN")
    return await request_json("GET", "https://api.x.com/2/tweets/search/recent",
        params={"query": q, "max_results": 10, "tweet.fields": "created_at,public_metrics"},
        headers={"Authorization": f"Bearer {token}"})


@app.get("/api/spotify/search")
async def spotify_search(q: str = Query(..., min_length=1, max_length=150), kind: str = "track"):
    client_id, client_secret = need_env("SPOTIFY_CLIENT_ID"), need_env("SPOTIFY_CLIENT_SECRET")
    basic = base64.b64encode(f"{client_id}:{client_secret}".encode()).decode()
    token_data = await request_json("POST", "https://accounts.spotify.com/api/token",
        data={"grant_type": "client_credentials"}, headers={"Authorization": f"Basic {basic}"})
    token = token_data.get("access_token")
    if not token:
        raise HTTPException(502, detail="Spotify did not return an access token.")
    if kind not in {"track", "album", "artist", "playlist"}:
        raise HTTPException(400, detail="kind must be track, album, artist, or playlist.")
    return await request_json("GET", "https://api.spotify.com/v1/search",
        params={"q": q, "type": kind, "limit": 10}, headers={"Authorization": f"Bearer {token}"})


@app.post("/api/ai/generate")
async def ai_generate(body: GenerateRequest):
    key = need_env("GEMINI_API_KEY")
    return await request_json("POST", "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent",
        params={"key": key}, json={"contents": [{"parts": [{"text": body.prompt}]}]})


@app.post("/api/ai/openai")
async def openai_generate(body: GenerateRequest):
    key = need_env("OPENAI_API_KEY")
    return await request_json("POST", "https://api.openai.com/v1/responses",
        headers={"Authorization": f"Bearer {key}"},
        json={"model": os.getenv("OPENAI_MODEL", "gpt-4.1-mini"), "input": body.prompt})


@app.post("/api/ai/huggingface")
async def huggingface_inference(body: GenerateRequest, model: str = Query(..., min_length=3, max_length=180)):
    token = need_env("HUGGINGFACE_TOKEN")
    if not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", model):
        raise HTTPException(400, detail="Model must use the owner/model format.")
    return await request_json("POST", f"https://router.huggingface.co/hf-inference/models/{quote(model, safe='/')}",
        headers={"Authorization": f"Bearer {token}"}, json={"inputs": body.prompt})


@app.get("/api/news")
async def news(q: str = Query("technology", min_length=1, max_length=100)):
    key = need_env("NEWSAPI_KEY")
    return await request_json("GET", "https://newsapi.org/v2/everything",
        params={"q": q, "pageSize": 10, "sortBy": "publishedAt", "apiKey": key})


@app.get("/api/games/search")
async def games_search(q: str = Query(..., min_length=1, max_length=100)):
    key = need_env("RAWG_API_KEY")
    return await request_json("GET", "https://api.rawg.io/api/games", params={"search": q, "page_size": 10, "key": key})


@app.get("/api/security/virustotal/url")
async def virustotal_url(url: str = Query(..., min_length=8, max_length=2048)):
    key = need_env("VIRUSTOTAL_API_KEY")
    url_id = base64.urlsafe_b64encode(url.encode()).decode().rstrip("=")
    return await request_json("GET", f"https://www.virustotal.com/api/v3/urls/{url_id}", headers={"x-apikey": key})


@app.get("/api/security/abuseipdb/check")
async def abuseipdb_check(ip: str = Query(..., min_length=3, max_length=45)):
    key = need_env("ABUSEIPDB_API_KEY")
    return await request_json("GET", "https://api.abuseipdb.com/api/v2/check",
        params={"ipAddress": ip, "maxAgeInDays": 90}, headers={"Key": key, "Accept": "application/json"})


@app.get("/api/security/shodan/host/{ip}")
async def shodan_host(ip: str):
    key = need_env("SHODAN_API_KEY")
    if not re.fullmatch(r"[0-9a-fA-F:.]{3,45}", ip):
        raise HTTPException(400, detail="Invalid IP address format.")
    return await request_json("GET", f"https://api.shodan.io/shodan/host/{quote(ip)}", params={"key": key})


@app.get("/api/instagram/me")
async def instagram_me():
    token, user_id = need_env("META_ACCESS_TOKEN"), need_env("INSTAGRAM_USER_ID")
    return await request_json("GET", f"https://graph.facebook.com/v22.0/{quote(user_id)}",
        params={"fields": "id,username,account_type,media_count", "access_token": token})


@app.get("/api/facebook/me")
async def facebook_me():
    token = need_env("META_ACCESS_TOKEN")
    return await request_json("GET", "https://graph.facebook.com/v22.0/me",
        params={"fields": "id,name", "access_token": token})


@app.get("/api/tiktok/me")
async def tiktok_me():
    token = need_env("TIKTOK_ACCESS_TOKEN")
    return await request_json("GET", "https://open.tiktokapis.com/v2/user/info/",
        params={"fields": "open_id,display_name,avatar_url"}, headers={"Authorization": f"Bearer {token}"})


@app.get("/api/telegram/me")
async def telegram_me():
    token = need_env("TELEGRAM_BOT_TOKEN")
    return await request_json("GET", f"https://api.telegram.org/bot{token}/getMe")


@app.get("/api/discord/me")
async def discord_me():
    token = need_env("DISCORD_BOT_TOKEN")
    return await request_json("GET", "https://discord.com/api/v10/users/@me", headers={"Authorization": f"Bot {token}"})


@app.get("/api/reddit/search")
async def reddit_search(q: str = Query(..., min_length=1, max_length=100)):
    client_id, secret = need_env("REDDIT_CLIENT_ID"), need_env("REDDIT_CLIENT_SECRET")
    user_agent = os.getenv("REDDIT_USER_AGENT", "ULTIMATE-API-HUB/1.0")
    basic = base64.b64encode(f"{client_id}:{secret}".encode()).decode()
    token_data = await request_json("POST", "https://www.reddit.com/api/v1/access_token",
        data={"grant_type": "client_credentials"}, headers={"Authorization": f"Basic {basic}", "User-Agent": user_agent})
    token = token_data.get("access_token")
    if not token:
        raise HTTPException(502, detail="Reddit did not return an access token.")
    return await request_json("GET", "https://oauth.reddit.com/search",
        params={"q": q, "limit": 10, "sort": "relevance"},
        headers={"Authorization": f"Bearer {token}", "User-Agent": user_agent})


# No arbitrary URL fetch/download proxy: that pattern can enable SSRF and access-control abuse.


# Configuration status only: this does not claim that an upstream provider is online.
PROVIDER_STATUS = [
    {"id":"youtube","name":"YouTube","category":"Social","env":["YOUTUBE_API_KEY"],"mode":"key"},
    {"id":"instagram","name":"Instagram","category":"Social","env":["META_ACCESS_TOKEN","INSTAGRAM_USER_ID"],"mode":"approval"},
    {"id":"facebook","name":"Facebook","category":"Social","env":["META_ACCESS_TOKEN"],"mode":"approval"},
    {"id":"tiktok","name":"TikTok","category":"Social","env":["TIKTOK_ACCESS_TOKEN"],"mode":"approval"},
    {"id":"reddit","name":"Reddit","category":"Social","env":["REDDIT_CLIENT_ID","REDDIT_CLIENT_SECRET"],"mode":"key"},
    {"id":"x","name":"X","category":"Social","env":["X_BEARER_TOKEN"],"mode":"key"},
    {"id":"discord","name":"Discord","category":"Social","env":["DISCORD_BOT_TOKEN"],"mode":"approval"},
    {"id":"telegram","name":"Telegram","category":"Social","env":["TELEGRAM_BOT_TOKEN"],"mode":"approval"},
    {"id":"gemini","name":"Gemini","category":"AI","env":["GEMINI_API_KEY"],"mode":"key"},
    {"id":"openai","name":"OpenAI","category":"AI","env":["OPENAI_API_KEY"],"mode":"key"},
    {"id":"huggingface","name":"Hugging Face","category":"AI","env":["HUGGINGFACE_TOKEN"],"mode":"key"},
    {"id":"virustotal","name":"VirusTotal","category":"Cybersecurity","env":["VIRUSTOTAL_API_KEY"],"mode":"key"},
    {"id":"abuseipdb","name":"AbuseIPDB","category":"Cybersecurity","env":["ABUSEIPDB_API_KEY"],"mode":"key"},
    {"id":"shodan","name":"Shodan","category":"Cybersecurity","env":["SHODAN_API_KEY"],"mode":"key"},
    {"id":"nvd","name":"NVD CVE","category":"Cybersecurity","env":[],"mode":"free"},
    {"id":"spotify","name":"Spotify","category":"Other","env":["SPOTIFY_CLIENT_ID","SPOTIFY_CLIENT_SECRET"],"mode":"key"},
    {"id":"newsapi","name":"NewsAPI","category":"Other","env":["NEWSAPI_KEY"],"mode":"key"},
    {"id":"rawg","name":"RAWG","category":"Other","env":["RAWG_API_KEY"],"mode":"key"},
    {"id":"open-meteo","name":"Open-Meteo","category":"Other","env":[],"mode":"free"},
    {"id":"github","name":"GitHub","category":"Other","env":[],"mode":"free"},
    {"id":"open-library","name":"Open Library","category":"Other","env":[],"mode":"free"},
    {"id":"frankfurter","name":"Frankfurter","category":"Other","env":[],"mode":"free"},
]
@app.get("/api/status")
async def api_status():
    items = []
    for provider in PROVIDER_STATUS:
        missing = [key for key in provider["env"] if not os.getenv(key, "").strip()]
        if provider["mode"] == "free":
            state = "ready"
            message = "No key required"
        elif missing:
            state = "needs_credentials"
            message = "Missing: " + ", ".join(missing)
        elif provider["mode"] == "approval":
            state = "configured_check_permissions"
            message = "Credentials found; provider approval and scopes may still be required"
        else:
            state = "configured"
            message = "Credentials found; upstream availability not tested"
        items.append({"id":provider["id"],"name":provider["name"],"category":provider["category"],"status":state,"message":message})
    return {"kind":"configuration_status_not_live_uptime","providers":items}


@app.get("/api/security/nvd/cves")
async def nvd_cves(keyword: str = Query(..., min_length=2, max_length=120), results_per_page: int = Query(10, ge=1, le=50)):
    headers = {}
    api_key = os.getenv("NVD_API_KEY", "").strip()
    if api_key:
        headers["apiKey"] = api_key
    return await request_json("GET", "https://services.nvd.nist.gov/rest/json/cves/2.0",
        params={"keywordSearch": keyword, "resultsPerPage": results_per_page}, headers=headers)
