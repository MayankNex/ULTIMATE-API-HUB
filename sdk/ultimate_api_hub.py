"""Small Python client for a running ULTIMATE API HUB backend."""
import os
import httpx
class APIHubError(RuntimeError): pass
class APIHub:
    def __init__(self, base_url=None, timeout=20.0):
        self.base_url=(base_url or os.getenv('API_HUB_URL','http://127.0.0.1:8000')).rstrip('/')
        self.timeout=timeout
    def get(self,path,**params):
        response=httpx.get(self.base_url+path,params=params,timeout=self.timeout)
        if response.is_error:
            try: detail=response.json().get('detail',response.text)
            except ValueError: detail=response.text
            raise APIHubError(f'API Hub returned HTTP {response.status_code}: {detail}')
        return response.json()
    def weather(self,latitude,longitude): return self.get('/api/weather',latitude=latitude,longitude=longitude)
    def currency(self,base='USD',symbols='INR'): return self.get('/api/currency',base=base,symbols=symbols)
    def books(self,query): return self.get('/api/books',q=query)
    def github_user(self,username): return self.get('/api/github/user/'+username)
    def public_ip(self): return self.get('/api/ip')
if __name__=='__main__': print(APIHub().currency('USD','INR'))
