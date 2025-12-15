# Context utilities (future use, currently minimal)

chat_history = []

def add_to_history(user_msg, bot_reply):
    chat_history.append({"user": user_msg, "bot": bot_reply})

