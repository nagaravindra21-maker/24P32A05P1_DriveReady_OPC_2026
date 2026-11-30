import os
from langchain_groq import ChatGroq

# Get API key securely from environment
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("Please set your GROQ_API_KEY environment variable.")

# Initialize Groq model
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

# Store conversation history
chat_history = []

# Function to ask questions
def ask(question):

    messages = [("system", SYSTEM)]

    messages.extend(chat_history)

    messages.append(("human", question))

    response = llm.invoke(messages)

    # Save conversation
    chat_history.append(("human", question))
    chat_history.append(("ai", response.content))

    return response.content


# Run chatbot continuously
print("Sweet Crumbs Bakery Chatbot")
print("Type 'exit' to stop.")
print("Type 'clear' to clear chat history.")

while True:

    question = input("\nYou: ")

    if question.lower() == "exit":
        print("Chatbot: Thank you! Have a nice day.")
        break

    if question.lower() == "clear":
        chat_history.clear()
        print("Chatbot: Conversation history cleared.")
        continue

    answer = ask(question)

    print("Chatbot:", answer)