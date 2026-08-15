from google import genai
import os
from dotenv import load_dotenv

load_dotenv()

print("API key found:", bool(os.getenv("GEMINI_API_KEY")))

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

response = client.models.generate_content(
    model="gemini-3.6-flash",
    contents="Explain artificial intelligence in 3 simple sentences."
)

print(response.text)
