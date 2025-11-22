from fastapi.middleware.cors import CORSMiddleware


from fastapi import FastAPI
from pydantic import BaseModel
from agents.master_agent import MasterAgent

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],     # later you can restrict to http://localhost:5173
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

master = MasterAgent()

class Request(BaseModel):
    intent: str
    query: str = ""
    customer_data: dict = None

@app.post("/run")
async def run(req: Request):
    result = await master.route(req.intent, req.query, req.customer_data)
    return result
