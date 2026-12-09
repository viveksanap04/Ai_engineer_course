import os 
from dotenv import load_dotenv
from groq import Groq


load_dotenv()
my_api_key=os.getenv("GROQ_api_key")

if not my_api_key:
       raise ValueError("API key kaha hai bhai")


client=Groq(api_key=my_api_key)
model="openai/gpt-oss-120b"


role="user"
prompt="suggest a name for my clothing company?"




message_system={
"role":"system",
"content":"you are brand manager of companey , suggest a name , name must be in one word"}

message = {
     "role":role,
     "content":prompt
     }

messages=[message_system,message]
   
#initial default is zero temperature , mence no creative , it could be till 2 only for groq model 
response=client.chat.completions.create(model=model,messages=messages,temperature=0)
print(response)


print("###########################333")

answer=response.choices[0].message.content
print(answer)

