from fastapi import FastAPI
from agent import CommunityAgent
from contextlib import asynccontextmanager


@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.agent = CommunityAgent()
    print("🚀 Agent initialized successfully!")
    yield
    print("🛑 Shutting down...")


app = FastAPI(lifespan=lifespan)


@app.get("/")
def home():
    return {"message": "Community Resource Helper Agent is running!"}


@app.get("/ask")
def ask_agent(query: str):
    agent = app.state.agent
    return agent.analyze_need(query)
