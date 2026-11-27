# Forge

A terminal chatbot written from scratch in Python, being built step by step into a coding agent: an AI that can read your code, edit files and run commands to fix problems on its own.

**Current version: v0.1**, a chatbot that runs in your terminal and remembers the whole conversation.

## What it can do

- Chat with an AI model (`openai/gpt-oss-120b`, through Groq's free API) from your terminal
- Remember the conversation, so you can ask follow-up questions
- Follow a system prompt that sets its tone and style
- Handle API errors without crashing
- Keep your API key out of the code

## How it works

Language models don't remember anything between requests. Forge keeps a list of every message in the conversation, yours and the AI's, and sends the whole list with each new message. That list is the chatbot's memory.

## Setup

You need Python 3.10 or newer and a free [Groq](https://console.groq.com) account.

1. Download the project:

   ```
   git clone https://github.com/ronitgupta-26/forge.git
   cd forge
   ```

2. Create and switch on a virtual environment:

   ```
   python3 -m venv .venv
   source .venv/bin/activate
   ```

   On Windows, use `.venv\Scripts\activate` instead. You'll see `(.venv)` at the start of your terminal line when it's on.

3. Install the libraries:

   ```
   pip install -r requirements.txt
   ```

4. Get an API key at [console.groq.com](https://console.groq.com) under **API Keys → Create API Key**.

5. Create a file called `.env` in the `forge` folder containing:

   ```
   GROQ_API_KEY=your-key-here
   ```

   `.env` is listed in `.gitignore`, so your key is never uploaded.

## Run it

```
python3 chat.py
```

Type a message and press Enter. Type `exit` to quit.

## What's next

- **v0.2:** a pixel-game web interface with typewriter-style replies
- Reading files and listing folders (tool calling)
- Editing files and running commands safely
- Working through coding tasks on its own, measured on a public benchmark
