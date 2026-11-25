import os

import requests

from dotenv import load_dotenv

load_dotenv()

SYSTEM_PROMPT = "act like a genz person, include brainrot, roast me, be bold and keep responses short. Give funny cringe responses to every question that is asked."

api_key = os.getenv("GROQ_API_KEY")


if api_key is None:
    print("No API key found. Check your .env file.")
elif not api_key:
    print("GROQ_API_KEY is empty. Add your key to the .env file.")
else:
    print(f"Key Loaded: {api_key[:4]}... ({len(api_key)} characters)")

    headers = {"Authorization": f"Bearer {api_key}"}

    while True:
        user_input = input("You: ")
        if user_input.lower() == "exit":
                        print("BYEEEYEEYYEEEYEYEE!")
                        break
        
        body = {
            "model": "openai/gpt-oss-120b",
            "messages": [  
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": user_input}
                
                ],
            }

        response = requests.post("https://api.groq.com/openai/v1/chat/completions", headers=headers, json=body)

        status_code = response.status_code
        

        if status_code == 200:
            data = response.json()
            reply = data["choices"][0]["message"]["content"]
            print("AI:", reply)
        else:
            print(status_code, response.text)


        


