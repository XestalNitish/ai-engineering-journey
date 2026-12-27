import time 
import asyncio

async def call_model(model_name, delay):
    print(f"calling model {model_name}")
    await asyncio.sleep(delay)
    print(f'{model_name} replied in {delay}')
    return f"{model_name} response after {delay} seconds"

async def main():
    start=time.time()
    await asyncio.gather(
        call_model("gpt-3.5",4),
        call_model("gpt-4",3),
        call_model("cloud",2),
        call_model("local",1)
    )
    round_time=time.time()-start
    print(f"Total time taken: {round_time} seconds")

asyncio.run(main())
