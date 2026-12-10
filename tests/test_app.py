from fastapi.testclient import TestClient
from backend.app.main import app
client=TestClient(app)
def test_health():
 r=client.get('/health'); assert r.status_code==200 and r.json()['status']=='ok'
def test_catalog():
 data=client.get('/api/catalog').json(); assert len(data['free'])>=5; assert any(x['id']=='youtube' for x in data['key_required'])
def test_bad_coordinates(): assert client.get('/api/weather?latitude=120&longitude=0').status_code==422
def test_bad_github_username(): assert client.get('/api/github/user/not a valid username').status_code==400
def test_missing_key(monkeypatch):
 monkeypatch.delenv('YOUTUBE_API_KEY',raising=False); r=client.get('/api/youtube/search?q=python'); assert r.status_code==503 and 'YOUTUBE_API_KEY' in r.json()['detail']
def test_empty_prompt(): assert client.post('/api/ai/generate',json={'prompt':''}).status_code==422

def test_api_status_shape():
 data=client.get('/api/status').json()
 assert data['kind']=='configuration_status_not_live_uptime'
 assert any(x['id']=='nvd' and x['status']=='ready' for x in data['providers'])
def test_nvd_requires_keyword():
 assert client.get('/api/security/nvd/cves').status_code==422
