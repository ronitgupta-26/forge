import os

from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")


if api_key is None:
    print("No API key found. Check your .env file.")
elif not api_key:
    print("GROQ_API_KEY is empty. Add your key to the .env file.")
else:
    print(f"Key Loaded: {api_key[:4]}... ({len(api_key)} characters)")