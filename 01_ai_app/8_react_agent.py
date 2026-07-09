# Day 15

# ReAct :   # Thought -> Action -> Observation
            # Thought -> Action -> Observation
            # Thought -> Action -> Observation
            # Thought -> Action -> Observation...


from google import genai
from google.genai import types
from dotenv import load_dotenv
import os

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("Gemini API key not found...")

client = genai.Client(api_key = API_KEY)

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

def project_tools(role):
    """
    Return Project recommendations
    """
    return """
    Project recommended:
    - AI chatbot
    - PDF RAG Assistant
    - Research Agent
    - Career Coach Agent
    """

TOOL_REGISTRY = {
    "SKILL_TOOL" : get_skills,
    "CERTIFICATION_TOOL": get_certificate,
    "PROJECT_TOOL": project_tools,
    "SALARY_TOOL": get_salary
}

#Agent
class CareerCoachAGent:
    def __init__(self, role):
        self.goal = role 
        self.observation = []

    # Think
    def think(self):
        prompt = f"""
        You are an AI career coach agent.
        User Goal: {self.goal}
        Available tools:
        "SKILL_TOOL"     
        "CERTIFICATION_TOOL"
        "PROJECT_TOOL"
        "SALARY_TOOL"

        Previous Observation : {self.observation}
        Think Carefully.
        Decide what information you still need.

        Return Only one from the following:
        SKILL_TOOL
        CERTIFICATION_TOOL
        PROJECT_TOOL
        SALARY_TOOL
        FINISH
        """

        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents = prompt
        )

        return response.text.strip()

    # Action
    def execute_action(self, action):
        tool = TOOL_REGISTRY.get(action)
        if tool:
            return tool(self.goal)
        return None


    def generate_final_plan(self):
        prompt = f"""
            User Goal: {self.goal}
            Collected Information: {self.observation}
            Generate:
            1. Career Summary
            2. Skills Required
            3. Certifications
            4. Projects
            5. Salary Expectation
            6. 90-Day Training roadmap
        """

        response = client.models.generate_content(
            model = 'gemini-2.5-flash',
            contents = prompt
        )
        print("="*60)
        print("Final Career Plan")
        print("="*60)
        print(response.text.strip())
    
    # ReAct Loop
    def run(self):
        step = 1
        while True:
            print("="*60)
            print(f"Step: {step}")
            print("="*60)

            # Thought
            action = self.think()
            print("******THOUGHT******")
            print(action) 

            #Finish
            if action == "FINISH":
                print("Enough information collected")
                break

            #Action
            result = self.execute_action(action)
            print("******ACTION******")
            
            # Observation
            print("******OBSERVATION******")
            print(result)

            self.observation.append(result)
            step+=1
        self.generate_final_plan()
    
goal = input("Enter you career goal: ")
agent = CareerCoachAGent(goal)
agent.run() 