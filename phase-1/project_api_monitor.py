import asyncio , time
import httpx
import json

URLS = [
    "https://api.github.com",
    "https://huggingface.co",
    "https://www.google.com",
    "https://pypi.org"
]

class APIMonitor:
    def __init__(self,urls):
        self.urls=urls
        self.results=[]
    async def check_url(self, client, url):
        start = time.time()
        try:
            response = await client.get(url)
            latency = round((time.time()-start)*1000,2)
            data={
            "url":url,
            "status_code":response.status_code,
            "latency":latency
             }
            return data
        except Exception as e:
            return {"url":url,"error":str(e)}
    async def main(self):
        async with httpx.AsyncClient()as client:
            try:
                tasks=[self.check_url(client, url) for url in self.urls ]
                self.results = await asyncio.gather(*tasks)
            except Exception as e:
                    print("Error:",str(e))
    def save_results(self,filename):
        with open(filename,"w")as f:
            json.dump(self.results,f,indent=4)

monitor = APIMonitor(URLS)
asyncio.run(monitor.main())
monitor.save_results("phase-1/api_monitor_results.json")