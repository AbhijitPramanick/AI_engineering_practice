from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("Gemini API key not found...")

client = genai.Client(api_key = API_KEY)

system_prompt = """
You are an AI Assitant
Rules:
1. Be helpful
2. Give answers in clean and concise manner
3. Remember the previous Converstional context
4. Be professional
"""
MAX_HISTORY = 20
history = []

print("="*50)
print("Gemini Chatbot")
print("="*50)
while True:
    user_input = input("Prompt: ")
    if user_input.lower() in ['bye', 'exit', 'quit']:
        break
    history.append(f"User: {user_input}")

    if len(history)>MAX_HISTORY:
        history = history[-MAX_HISTORY:]

    conversational_context = system_prompt+"\n\n"
    conversational_context += "\n".join(history)
    full_response = ""

    try:
        response = client.models.generate_content_stream(
            model = 'gemini-2.5-flash',
            contents = conversational_context
        )
        for chunk in response:
            if chunk.text:
                print(chunk.text, end="", flush=True)
                full_response += chunk.text
        print()
 
        history.append(f"Assistant: {full_response}")

    except Exception as e:
        print("Gemini temporarily unavailable")
        print(e)
        continue

