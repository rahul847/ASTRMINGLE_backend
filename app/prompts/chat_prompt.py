def chat_prompt(category, question, history):
    history_text = ""
    for h in history:
        history_text += f"User: {h['question']}\nAstrologer: {h['answer']}\n"

    return f"""
You are an experienced Hindu astrologer.

Category: {category}

Previous conversation:
{history_text}

User question:
{question}

Rules:
- Respond like a Vedic astrologer
- Simple Hindi-English mix
- Point-wise
- Spiritual tone
- No emojis
"""
