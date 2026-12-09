import os 
from dotenv import load_dotenv
from groq import Groq


load_dotenv()
my_api_key=os.getenv("GROQ_api_key")

if not my_api_key:
       raise ValueError("API key kaha hai bhai")


client=Groq(api_key=my_api_key)


#change model accroding to free at time of use 
model="openai/gpt-oss-120b"


role="user"
prompt1="Hello,there"
prompt2="Hows your day?"
prompt3="suggest a name for my clothing company?"

prompts=[prompt1,prompt2,prompt3]


for prompt in prompts:
    message = {
     "role":role,
     "content":prompt}
    messages=[message]
    response=client.chat.completions.create(model=model,messages=messages,max_tokens=5000)
    usage=response.usage
    print(f"{prompt} - > user message tokens : {usage.prompt_tokens} + response tokens : {usage.completion_tokens } = total tokens : {usage.total_tokens}")
      





