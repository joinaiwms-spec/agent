from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from assistant.api.routes import router as assistant_router

app = FastAPI(title="Modular AI Assistant")

# Allow CORS for web UI and future integrations
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(assistant_router, prefix="/api")

# TODO: Add web UI endpoint and static file serving for frontend integration

@app.get("/")
def root():
    return {"message": "Welcome to the Modular AI Assistant API!"}

# Placeholder: Mount agent endpoints, streaming, logging, etc.