from typing import Dict, List


# Temporary in-memory storage
# session_id -> list of conversation messages
conversation_memory: Dict[str, List[dict]] = {}


MAX_MESSAGES = 10


def get_conversation(session_id: str) -> List[dict]:
    """
    Return the conversation history for one session.
    """

    return conversation_memory.get(session_id, [])


def add_message(
    session_id: str,
    role: str,
    content: str,
) -> None:
    """
    Save one user or assistant message.
    """

    if session_id not in conversation_memory:
        conversation_memory[session_id] = []

    conversation_memory[session_id].append(
        {
            "role": role,
            "content": content,
        }
    )

    # Keep only the most recent messages
    conversation_memory[session_id] = conversation_memory[
        session_id
    ][-MAX_MESSAGES:]


def clear_conversation(session_id: str) -> bool:
    """
    Delete one conversation session.
    """

    if session_id in conversation_memory:
        del conversation_memory[session_id]
        return True

    return False