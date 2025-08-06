import os

class Config:
    OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY", "")
    SITE_URL = os.getenv("SITE_URL", "")
    SITE_NAME = os.getenv("SITE_NAME", "")
    # Add future API keys and config here