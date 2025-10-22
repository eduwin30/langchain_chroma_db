# memory.py
from langchain_community.chat_message_histories import FileChatMessageHistory

def get_message_history(session_id: str):
    return FileChatMessageHistory(f"chat_history_{session_id}.json")
