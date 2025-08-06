from rich.console import Console
from rich.prompt import Prompt
import httpx

API_URL = "http://localhost:8000/prompt"

def main():
    console = Console()
    console.print("[bold green]Welcome to the AI Assistant CLI![/bold green]")
    while True:
        user_input = Prompt.ask("[bold blue]You[/bold blue]")
        if user_input.lower() in {"exit", "quit"}:
            console.print("[bold red]Goodbye![/bold red]")
            break
        # Send prompt to backend
        try:
            with httpx.Client() as client:
                response = client.post(API_URL, json={"prompt": user_input})
                if response.status_code == 200:
                    data = response.json()
                    console.print(f"[bold magenta]Assistant:[/bold magenta] {data.get('response')}")
                else:
                    console.print(f"[bold red]Error:[/bold red] {response.text}")
        except Exception as e:
            console.print(f"[bold red]Connection error:[/bold red] {e}")

if __name__ == "__main__":
    main()