import os
from dotenv import load_dotenv

load_dotenv()

from agents.support_agent import SupportAgent
from agents.churn_agent import ChurnAgent
from agents.onboarding_agent import OnboardingAgent

class MasterAgent:
    def __init__(self):
        self.support_agent = SupportAgent()
        self.churn_agent = ChurnAgent()
        self.onboarding_agent = OnboardingAgent()

    async def route(self, intent: str, query: str, customer_data: dict = None):

        if intent == "support":
            return await self.support_agent.answer(query)

        elif intent == "churn":
            return await self.churn_agent.analyze(customer_data)

        elif intent == "onboard":
            return await self.onboarding_agent.guide(customer_data)

        else:
            return {
                "error": "Unknown intent",
                "supported": ["support", "churn", "onboard"]
            }
