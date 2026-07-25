import requests


OLLAMA_URL = "http://127.0.0.1:11434/api/chat"
OLLAMA_MODEL = "gemma2:2b"


SYSTEM_MESSAGE = """
You are a professional customer-support assistant.

Rules:
- Reply politely and clearly.
- Keep the answer reasonably short.
- Give practical troubleshooting steps.
- Use previous conversation messages when relevant.
- Do not repeat advice that the customer has already tried.
- Ask for more information when necessary.
- Never ask for passwords, OTPs, bank PINs or complete card details.
- If the problem cannot be solved safely, recommend escalation to a human agent.
""".strip()


def generate_customer_care_reply(
    message: str,
    conversation_history: list[dict] | None = None,
) -> str:
    """
    Generate a customer-care reply with optional conversation history.
    """

    messages = [
        {
            "role": "system",
            "content": SYSTEM_MESSAGE,
        }
    ]

    if conversation_history:
        messages.extend(conversation_history)

    messages.append(
        {
            "role": "user",
            "content": message,
        }
    )

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": OLLAMA_MODEL,
            "messages": messages,
            "stream": False,
        },
        timeout=90,
    )

    response.raise_for_status()

    data = response.json()

    return data["message"]["content"].strip()