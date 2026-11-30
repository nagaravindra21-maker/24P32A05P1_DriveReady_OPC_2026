import os
from langchain_groq import ChatGroq

# Get API key securely
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("Please set your GROQ_API_KEY environment variable.")

# Initialize Groq model
llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0,
    api_key=api_key
)

# Structured system prompt
SYSTEM = """
You are the AI assistant for Sweet Crumbs Home Bakery.

Business Facts:
1. We bake cakes to order.
2. Orders require 24 hours' notice.
3. All cakes have eggless versions.

Rules:
1. Never promise delivery times.
2. Never invent prices or flavors.
3. If you don't know something, say so.
4. Reply politely in under 60 words.

Response Format:
Answer: Give a clear answer.
Next Step: Suggest what the customer should do next.
"""

# Conversation history
chat_history = []

# Function to validate and answer questions
def ask(question):

    # Input validation
    if not question.strip():
        return "Please enter a valid question."

    if len(question) > 500:
        return "Please enter a shorter question (maximum 500 characters)."

    # Prepare messages
    messages = [("system", SYSTEM)]

    messages.extend(chat_history)

    messages.append(("human", question))

    try:
        # Get AI response
        response = llm.invoke(messages)

        answer = response.content

        # Save conversation
        chat_history.append(("human", question))
        chat_history.append(("ai", answer))

        return answer

    except Exception:
        return "Sorry, something went wrong. Please try again."


# Main chatbot
print("Welcome to Sweet Crumbs Home Bakery!")
print("Type 'clear' to clear history.")
print("Type 'exit' to stop.")

while True:

    question = input("\nYou: ")

    if question.lower().strip() == "exit":
        print("Chatbot: Thank you for contacting Sweet Crumbs!")
        break

    elif question.lower().strip() == "clear":
        chat_history.clear()
        print("Chatbot: Conversation history cleared.")

    else:
        answer = ask(question)
        print("\nChatbot:", answer)