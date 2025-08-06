from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from agents import AssistantAgent
from pydantic import BaseModel

app = FastAPI(title="AI Assistant Backend")

# Allow CORS for web UI development
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"message": "AI Assistant Backend is running."}

assistant_agent = AssistantAgent()

class PromptRequest(BaseModel):
    prompt: str
    context: dict = None

@app.post("/prompt")
def handle_prompt(request: PromptRequest):
    result = assistant_agent.handle_prompt(request.prompt, request.context)
    return result