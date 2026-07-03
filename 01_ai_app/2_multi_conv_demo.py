from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("Gemini API Key not found...")

# Create Gemini Client
client = genai.Client(api_key = API_KEY)

#Store Chat history

history = []

system_prompt = """
You are a frienfly AI Assistant.
Rules:
1. Be helpful
2. Be prefessional
3. Keep answer clean and concise
4. Remember previous conversation context
"""

print("="*60)
print("Gemini Chatbot")
print("="*60)

while True:
    user_input = input("Prompt:")
    if user_input.lower() in ["bye", "quit", "exit"]:
        break 

    history.append(f"User: {user_input}")
    conversation_context = system_prompt+"\n"
    conversation_context+= "\n".join(history)
    try:
        response = client.models.generate_content(
            model = "gemini-2.5.flash",
            contents = conversation_context
        )

        bot_response = response.text
        print(f"\n Gemini: {bot_response}")

        #store bot_response
        history.append(f"Assistant: {bot_response}")
    except Exception as ex:
        print("Gemini service temporarily unavailable.")
        print(ex)
        continue