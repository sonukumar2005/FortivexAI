
import cohere

from app.config import COHERE_API_KEY, COHERE_MODEL
from agent.prompts import SALES_SYSTEM_PROMPT
from rag.retriever import retrieve_context

# Initialize Cohere client
client = cohere.ClientV2(api_key=COHERE_API_KEY)

def generate_sales_response(message: str, history=None):

    # 1. Retrieve relevant company information using RAG
    context = retrieve_context(message)

    # 2. Prepare conversation history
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

            Instructions:
            - Answer using the company knowledge.
            - Do not invent company information.
            - Be polite and conversational.
            - Understand customer requirements.
            """
        }
    ]

    # 3. Add previous conversation
    for item in history:

        if ": " in item:
            role, content = item.split(": ", 1)

            if role in ["user", "assistant"]:
                messages.append({
                    "role": role,
                    "content": content
                })

    # 4. Add current customer message
    messages.append({
        "role": "user",
        "content": message
    })

    # 5. Generate response using Cohere
    response = client.chat(
        model=COHERE_MODEL,
        messages=messages,
        temperature=0.4,
        max_tokens=300
    )

    # 6. Return AI response
    return response.message.content[0].text.strip()