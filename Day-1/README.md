# Day-1: Basic LLM Integration Using Groq

## Project Name
Sweet Crumbs Home Bakery Chatbot

## Objective
To create a basic AI chatbot using Python, LangChain and Groq API.

## Technologies Used
- Python
- LangChain
- Groq API
- VS Code

## Installation

Install the required Python package:

```bash
pip install langchain-groq
```

## Implementation

1. Import required libraries.
2. Configure the Groq API key.
3. Initialize the ChatGroq model.
4. Create a system prompt for Sweet Crumbs Home Bakery.
5. Create an `ask()` function to send questions to the AI model.
6. Display the chatbot response.

## Business Rules

- Orders are baked fresh after receiving them.
- Orders require 24 hours' notice.
- Eggless cake versions are available.
- Never promise delivery times.
- Reply politely in under 60 words.

## Execution

Run the Python program:

```bash
python task.py
```

## Sample Input

```text
Can I get my order tomorrow?
```

## Sample Output

```text
We require at least 24 hours' notice for all orders.
If you place your order now, we can prepare it for
tomorrow, though we can't guarantee a specific
delivery time.
```

## Learning Outcomes

- Understood what an LLM is.
- Learned how to connect Python with Groq API.
- Learned basic LangChain integration.
- Created a system prompt.
- Built a basic AI chatbot using Python.

## Status

Day-1 Task Completed Successfully.
