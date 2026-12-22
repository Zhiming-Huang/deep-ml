def encode_chat(user_message: str, system_message: str = None) -> list:
    """
    Build a Llama-3-style chat template token sequence.

    Args:
        user_message: the user's message (string)
        system_message: optional system message (string). If None, use
            "You are a helpful assistant.".

    Returns:
        A list of integer token IDs.
    """
    def encode(text):
        return [ord(c) for c in text]
    
    if not system_message:
        system_message = "You are a helpful assistant."

    sys_mess = [1, 2] + encode('system') + [3] + encode("\n\n") + encode(system_message) + [4]
    usr_mess = [2] + encode('user') + [3] + encode("\n\n") + encode(user_message) + [4]
    assistant = [2] + encode('assistant') + [3] + encode("\n\n")

    return sys_mess + usr_mess + assistant



