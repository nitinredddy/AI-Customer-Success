from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv()

class ChurnAgent:
    def __init__(self):
        self.llm = ChatGroq(
            model="llama-3.1-8b-instant",
            temperature=0.2
        )

    async def analyze(self, customer_data: dict):

        prompt = f"""
You are a Customer Success AI specialized in churn prediction.

Customer data:
{customer_data}

Analyze:
1. Is this customer at risk of churning?
2. Why?
3. Give 3 recommended actions for the CSM team

Answer in bullet points.
"""

        response = await self.llm.ainvoke(prompt)

        return {
            "agent": "ChurnAgent",
            "analysis": response.content
        }
