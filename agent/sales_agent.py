
from groq import Groq
from app.config import GROQ_API_KEY, GROQ_MODEL
from agent.prompts import SALES_SYSTEM_PROMPT
from rag.retriever import retrieve_context

client = Groq(api_key=GROQ_API_KEY)

def generate_sales_response(message: str, history=None):

    # Retrieve relevant company information using RAG
    context = retrieve_context(message)

    # Prepare previous conversation
    history = history or []

    messages = [
        {
            "role": "system",
            "content": SALES_SYSTEM_PROMPT
        },
        {
            "role": "system",
            "content": f"""
            Company Knowledge:
            {context}

            Use this knowledge to answer.
            Do not invent company information.
            """
        }
    ]

    # Add conversation history
    for item in history:
        if ": " in item:
            role, content = item.split(": ", 1)

            if role in ["user", "assistant"]:
                messages.append({
                    "role": role,
                    "content": content
                })

    # Add current customer message
    messages.append({
        "role": "user",
        "content": message
    })

    # Generate response using Groq
    response = client.chat.completions.create(
        model=GROQ_MODEL,
        messages=messages,
        temperature=0.4,
        max_completion_tokens=300
    )

    return response.choices[0].message.content.strip()