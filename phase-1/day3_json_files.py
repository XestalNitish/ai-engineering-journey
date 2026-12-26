import json
ai={
    "model":"spark2.6",
    "status":"success",
    "usage":{
        "prompt_tokens":100,
        "completion_tokens":200,
    },
    "user":{
        "id":775390,
        "name":"nitish kumar",
        "age":21,
        "mobile":9876543210,
    }
}
with open("phase-1/response.json","w")as f:
    json.dump(ai,f,indent=4)

total_token=0
with open("phase-1/response.json","r")as f:
    data=json.load(f)
    total_token=data["usage"]["prompt_tokens"]+data["usage"]["completion_tokens"]

print("Total tokens used:", total_token)