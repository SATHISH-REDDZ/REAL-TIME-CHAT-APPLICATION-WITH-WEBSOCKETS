from app.models.message import Message

class AIService:
    @staticmethod
    def generate_response(prompt, context=None):
        prompt_lower = prompt.lower().strip()

        if "summarize" in prompt_lower or "summary" in prompt_lower:
            return (
                "🤖 **AI Summary**: Today's chat highlights include WebSocket event handling, "
                "database ORM models, direct messaging setup, and real-time reactions."
            )
        elif "help" in prompt_lower or "command" in prompt_lower:
            return (
                "🤖 **AI Assistant Help**:\n"
                "- Type `@ai summarize` to get a room summary.\n"
                "- Type `@ai help` for commands.\n"
                "- Ask any question to get an instant answer!"
            )
        elif "hello" in prompt_lower or "hi" in prompt_lower:
            return "🤖 Hello! I am your AI Chat Assistant. How can I help you today?"
        else:
            return f"🤖 **AI Answer**: Great question! Related to '{prompt[:30]}...', WebSockets enable low-latency bidirectional real-time communication between browser and server."
