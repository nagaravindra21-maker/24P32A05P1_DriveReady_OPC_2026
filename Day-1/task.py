
import os
from langchain_groq import ChatGroq

# Enter your Groq API key
api_key = os.getenv("GROQ_API_KEY")

llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0,
    api_key=api_key
)
# System prompt
SYSTEM = """
You are the assistant for Sweet Crumbs Home Bakery.

Facts:
We bake to order.
Orders need 24 hours' notice.
All cakes have eggless versions.

Rules:
Never promise delivery times.
If you do not know, say so.

Format:
Reply politely in under 60 words.
"""

# Function to ask questions
def ask(question):
    return llm.invoke([
        ("system", SYSTEM),
        ("human", question)
    ]).content

# Test the chatbot
print(ask("Can I get my order tomorrow?"))
