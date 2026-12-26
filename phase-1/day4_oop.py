class AIModel:
    def __init__(self, model, provider, max_tokens):
        self.model=model
        self.provider=provider
        self.max_tokens=max_tokens  
        self.info={
            "model":self.model,
            "provider":self.provider,
            "max_tokens":self.max_tokens
        }

class chatmodel(AIModel):
    def __init__(self,model,provider,max_tokens,temperature,):
        super().__init__(model,provider,max_tokens)
        self.temperature=temperature
        self.info["temperature"] = self.temperature

    def generate(self, prompt):
        print(f"[{self.model} @ temp={self.temperature}] Replying to: {prompt}")

bot=chatmodel("spark2.6","xtoken",9999,0.9)
print(bot.info)
bot.generate("Hello, how are you?")