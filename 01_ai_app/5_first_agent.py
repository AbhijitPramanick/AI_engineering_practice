# Agent = Goal -> Reason -> Plan -> Execute -> Result
# Assistant vs Agent -> Assistant is going to answer a query, An Agent is going to perform steps like: Goal, Reason, Plan, Execute and Give Result

from google import genai
from dotenv import load_dotenv
import os
import time

# Load environment variables
load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY")
if not API_KEY:
    raise ValueError("Gemini API key not found...")
client = genai.Client(api_key = API_KEY)

# Agent
class RoadMapAgent:
    """
    Agent that generates a roadmap
    """
    def __init__(self, goal):
        # goal is user's input
        self.goal = goal

    # Step 1 : Reasoning
    def reason(self):
        print("[Agent] Understanding Goal..")
        prompt = f"""
        User Goal: {self.goal}
        Identify all required skills.
        Return only the skills.
        """

        response = client.models.generate_content(
            model = 'gemini-2.5-flash',
            contents = prompt
        )

        return response.text
    
    # Step 2: Planning
    def plan(self, skills):
        print("\n[Agent] Generating Plan...")
        prompt = f"""
        User Goal: {self.goal}
        Required Skills: {skills}
        Arrange these skills in the best learning order
        """
        response = client.models.generate_content(
            model = 'gemini-2.5-flash',
            contents = prompt
        )
        return response.text
    
    # Step 3: Execute
    def execute(self, plan):
        print("\n[Agent] Executing Plan...")
        prompt = f"""
        User Goal: {self.goal}
        Learning Plan: {plan}
        Create a detailed 90-day Raodmap
        """

        response = client.models.generate_content(
            model = 'gemini-2.5-flash',
            contents = prompt
        )
        return response.text

    def run(self):
        skills = self.reason()
        time.sleep(1)
        plan = self.plan(skills)
        time.sleep(1)
        roadmap = self.execute(plan)

        print("\n"+"*"*50)
        print("Final Roadmap:")
        print("\n"+"*"*50)
        print(roadmap)

print("="*50)
print("Welcome to Roadmap Agent")
print("="*50)
goal = input("Enter your goal: ")
agent = RoadMapAgent(goal)
agent.run()