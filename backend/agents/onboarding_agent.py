from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv()

class OnboardingAgent:
    def __init__(self):
        self.llm = ChatGroq(
            model="llama-3.1-8b-instant",
            temperature=0.2
        )

    async def guide(self, customer_data: dict):

        prompt = f"""
You are an AI Onboarding Specialist.

Customer data:
{customer_data}

Create:
1. A 5-step onboarding plan
2. Engagement tips
3. Time-to-value strategy
"""

        response = await self.llm.ainvoke(prompt)

        return {
            "agent": "OnboardingAgent",
            "plan": response.content
        }
