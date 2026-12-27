import os , json 

class PromptVault:
    def __init__(self , filename):
        self.filename= filename
        self.prompts = self.load_prompts()
    def load_prompts(self):
        if os.path.exists(self.filename):
            with open (self.filename,"r")as f:
                return json.load(f)
        else:
            return []
    def save_prompts(self):
        with open (self.filename,"w")as f:
            json.dump(self.prompts,f,indent=4)
    def add_prompt(self, title ,text, tags):
        prompt={
            "title":title,
            "text":text,
            "tags":tags,
        }
        self.prompts.append(prompt)
        self.save_prompts()
    def search_by_tag(self, tag):
        found = False
        for p in self.prompts:
            if tag in p["tags"]:
                print(p)
                found = True
        if not found:
            print("Given tag is not available")

vault = PromptVault("phase-1/prompts.json")
print("="*50)
print("|         welcome to PromptVault CLI             |")
print("| choice:-                                       |")
print("| 1. Add  2. View All  3. Search  4. Exit:       |")
print("="*50)

while True:
   
    choice= int(input("choice:-"))
    if choice == 1:
        title= input("Enter title : ")
        text= input("Enter main prompt/text : ")
        tags = input("Tags (comma se): ").split(",")
        vault.add_prompt(title=title,text=text,tags=tags)
        print("Your prompt is added")
    elif choice == 2:
        data= vault.load_prompts()
        print(data)
    elif choice == 3:
        tag= input("Enter tag : ")
        vault.search_by_tag(tag=tag)
    elif choice==4:
        break
    else:
        print("Plz chose correct option!!")