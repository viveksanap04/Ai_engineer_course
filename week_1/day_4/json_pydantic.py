import os
import json
from dotenv import load_dotenv
from groq import Groq
from pydantic import BaseModel

# Load environment variables from the .env file so we don't hardcode secrets
load_dotenv()

# Grab the Groq API key and stop immediately if it's missing
my_api_key = os.getenv("GROQ_API_KEY")
if not my_api_key:
    raise ValueError("GROQ_API_KEY is missing from .env file")

# Set up the Groq client using our API key
client = Groq(api_key=my_api_key)

# Choose the LLM we want to use and set the default message role
model = "openai/gpt-oss-120b"
role = "user"


# Define the exact structure we want the AI to return using Pydantic
class Ticket(BaseModel):
    name: str
    email: str
    issue: str


# Convert our Pydantic model into a standard JSON schema that the LLM can understand
schema = Ticket.model_json_schema()

# Force the model's output to be valid JSON
response_format = {
    "type": "json_object"
}

# Give the AI clear instructions on its job, the fields to extract, and the rules to follow
system_prompt = f"""
you are a customer support ticket information extractor

extract the following information from customer ticket:
-customer name
-customer email 
-customer issue


Follow the json schema strictly:

{json.dumps(schema, indent=2)}

Return only a valid json object.
if information is missing use a empty string.
Do not invent information.
"""

# Package the system instructions into the format expected by the API
message_system = {
    'role': "system",
    "content": system_prompt
}

# Sample customer message containing a mix of useful details and irrelevant personal info
text = """
Hello, my name is vivek.
Yesterday I broke up with my girlfriend Nikita.
I have an andriod pphone  which is not working at all.
My address is Mumbai.
My email is abc@gmail.com.
My contact number is 82145.
"""

# Wrap the raw customer text inside a clear user prompt
prompt = f"""
This is a customer support ticket.

Extract the customer's personal information and issue
according to the given schema.

Customer Ticket:
{text}
"""

# Package the user prompt into a message dictionary
message = {
    "role": role,
    "content": prompt
}

# Combine the system rules and user input into a single conversation list
messages = [
    message_system,
    message
]

# Send the request to Groq and get the structured response back
response = client.chat.completions.create(
    model=model,
    messages=messages,
    response_format=response_format
)

# Pull the actual text content out of the API response
answer = response.choices[0].message.content

print("\n========== Raw json response ==========")
print(answer)

# Parse the raw JSON string into a Python dictionary, then validate it against our Ticket model
raw_json = answer
data_file = json.loads(raw_json)
ticket = Ticket(**data_file)

# Print each extracted field cleanly
print("\n========== structured ticket data ==========")
print("Customer Name :", ticket.name)
print("Email         :", ticket.email)
print("Issue         :", ticket.issue)

# Convert the validated Pydantic object back into a standard Python dictionary for easy use elsewhere
ticket_dict = ticket.model_dump()

print("\n========== final python dictionary ==========")
print(ticket_dict)
