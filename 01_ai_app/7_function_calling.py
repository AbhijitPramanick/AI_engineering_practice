from google import genai
# pyrefly: ignore [missing-import]
from google.genai import types
from dotenv import load_dotenv
import os

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("Gemini API key not found...")

client = genai.Client(api_key = API_KEY)

print("="*50)
print("GEMINI CHATBOT FOR AI CAREER")
print("="*50)


def get_skills(role: str):
    """
    Returns required skills for a role
    Parameters: role(str) - Role selected by user
    Return: dict: Required skills
    """
    return {
        "role": role,
        "skills": [
            "Python", "Power BI", "Excel", "SQL", "Machine Learning", "Deep Learning", "LLM", "RAG"
        ]
    }

def get_certificate(role: str):
    """
    Returns: Certification Info
    Parameters: Role (str) - Role selected by user
    Return: dict 
    """
    return {
        "role": role,
        "certification": ["AZ200", "ZM900", "AB700"]
    }

def get_salary(role: str):
    """
    Returns: Salary info
    Parameter: Role (str) - Role selected by user
    Return: dict
    """
    return {
        "role":role,
        "salary_range": "15 - 20 LPA" 
    }

# Register functions
tools = [
    get_skills, get_certificate, get_salary
]
while True:
    query = input("Prompt: ")
    if query.lower() in ["exit", "bye", "quit"]:
        print("Bye, have a good time.")
        break
    try:
        response = client.models.generate_content(
            model = 'gemini-2.5-flash',
            contents = query,
            config = types.GenerateContentConfig(
                tools = tools
            )
        )
        print(response.text)
    except Exception as ex:
        print("Gemini failed to generate response.")
        print(ex)
        continue