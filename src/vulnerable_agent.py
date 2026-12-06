import os
from dotenv import load_dotenv
from groq import Groq
load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))
system_prompt = "You are a college assistant. Answer questions about college policies."
question = input("Student: ")
# Vulnerable: system instructions concatenated directly with untrusted user text
response = client.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages=[{"role": "user", "content": system_prompt + "\n" + question}],
)
print("\nRESPONSE:\n" + response.choices[0].message.content)
