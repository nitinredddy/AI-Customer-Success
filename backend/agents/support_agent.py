from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv()

class SupportAgent:
    def __init__(self):
        self.llm = ChatGroq(
            model="llama-3.1-8b-instant",   # ✅ working model
            temperature=0.2
        )

    async def answer(self, query: str):

        prompt = f"""
You are a Customer Support AI agent for a SaaS product.

User Question:
{query}

Provide a clear, short, helpful answer.
"""

        response = await self.llm.ainvoke(prompt)

        return {
            "agent": "SupportAgent",
            "answer": response.content
        }
