class ImageAgent:
    """
    Specialized agent for image generation and analysis using APIs or local models.
    """
    def __init__(self, tools=None):
        self.tools = tools or {}

    def handle_image_task(self, task, context=None):
        """Handles image generation or analysis tasks."""
        pass