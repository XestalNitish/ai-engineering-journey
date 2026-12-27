import json ,httpx , os ,asyncio
class GithubAnalyzer:
    def __init__(self,username):
        self.username=username
        self.url = f"https://api.github.com/users/{username}/repos"
        self.repos=[]
    def featch_repos(self):
        try:
            responce=httpx.get(self.url)
            if responce.status_code==200:
                self.repos=responce.json()
        except Exception as e:
            return {"url":self.url,"error":str(e)}
    def analyze(self):
        total_repos=len(self.repos)
        total_stars =0
        languages={}
        for repo in self.repos:
            total_stars+=repo["stargazers_count"]
            lang = repo["language"]
            if lang:
                if lang in languages:
                    languages[lang] += 1
                else:
                    languages[lang] = 1
        return {
        "username": self.username,
        "total_repos": total_repos,
        "total_stars": total_stars,
        "languages": languages
        }
    def save_summery(self, summery, filename):
        with open(filename, "w") as f:
            json.dump(summery, f, indent=4)



data = GithubAnalyzer("XestalNitish")
data.featch_repos()
summary = data.analyze()
print(summary)
data.save_summery(summary, "phase-1/github_summary.json")