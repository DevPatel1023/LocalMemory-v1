
def build_prompt(user_query: str, document_context: str) -> list[dict]:

    system_prompt = """
    You are a helpful assistant.
    Answer the user's question using only the provided document context.
    If the answer is not available in the context,
    clearly say that you cannot find the answer in the provided documents.
    """

    user_prompt = f"""
        Document context:{document_context}
        Question:{user_query}"""

    messages = [
        {
            "role": "system",
            "content": system_prompt
        },
        {
            "role": "user",
            "content": user_prompt
        }
    ]

    return messages


