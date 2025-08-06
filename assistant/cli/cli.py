from rich.console import Console

console = Console()

def main():
    console.print("[bold green]Welcome to the Modular AI Assistant CLI![/bold green]")
    # TODO: Implement CLI interaction loop, streaming, and logging
    while True:
        prompt = console.input("[bold blue]You:[/bold blue] ")
        if prompt.lower() in ("exit", "quit"): break
        # TODO: Route prompt to AssistantAgent and stream response
        console.print(f"[bold magenta]Assistant:[/bold magenta] (response placeholder)")

if __name__ == "__main__":
    main()