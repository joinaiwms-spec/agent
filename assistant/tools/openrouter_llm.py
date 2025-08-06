import requests
import json

class OpenRouterLLMTool:
    """
    Tool for interacting with OpenRouter LLMs (Mistral, Claude, LLaVA, etc.), supporting chat completions and function calling.
    """
    def __init__(self, api_key, site_url=None, site_name=None):
        self.api_key = api_key
        self.site_url = site_url
        self.site_name = site_name
        self.base_url = "https://openrouter.ai/api/v1/chat/completions"

    def chat_completion(self, model, messages, functions=None):
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
        }
        if self.site_url:
            headers["HTTP-Referer"] = self.site_url
        if self.site_name:
            headers["X-Title"] = self.site_name
        payload = {
            "model": model,
            "messages": messages,
        }
        if functions:
            payload["functions"] = functions
        response = requests.post(
            url=self.base_url,
            headers=headers,
            data=json.dumps(payload)
        )
        response.raise_for_status()
        return response.json()

    # TODO: Add function calling support and streaming if needed