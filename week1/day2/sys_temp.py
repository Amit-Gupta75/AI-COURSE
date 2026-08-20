import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq


load_dotenv()

my_api_key = os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("Api key not found or api key error")


client = Groq(api_key=my_api_key)

model = "openai/gpt-oss-120b"

role="user"

prompt="Tell me about virat kohli"

#message_system
message_system={
    "role":"system",
    "content":"You are a helpful assistant"
}

#message me role and content
message={
    "role":role,
    "content":prompt
}

messages=[message_system,message]


#TEMPERATURE
response = client.chat.completions.create(
    model=model,
    messages=messages,
    temperature=2
)

#print(response)


print("######################################")

answer = response.choices[0].message.content

print(answer)