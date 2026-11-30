# Day-3: AI Chatbot with Structured Prompting and Error Handling

## Project Name
Sweet Crumbs Home Bakery Chatbot

## Objective
To develop an improved AI chatbot using Python, LangChain and Groq API with structured prompts, conversation history, input validation and error handling.

## Technologies Used
- Python
- LangChain
- Groq API
- VS Code

## Installation

Install the required package:

```bash
pip install langchain-groq
```

## Features

1. Structured system prompting.
2. Maintains conversation history.
3. Validates user input.
4. Handles errors during AI responses.
5. Supports clear and exit commands.
6. Provides customer-friendly responses.
7. Uses environment variables to protect the API key.

## Business Rules

- Orders require 24 hours' notice.
- All cakes have eggless versions.
- Never promise delivery times.
- Never invent prices or flavors.
- Reply politely in under 60 words.

## Implementation

1. Import required Python libraries.
2. Get the Groq API key securely.
3. Initialize the ChatGroq model.
4. Create a structured system prompt.
5. Store conversation history using a list.
6. Validate user questions.
7. Send questions and conversation history to the AI model.
8. Handle errors using try-except.
9. Display the chatbot response.

## Special Commands

| Command | Description |
|---|---|
| clear | Clear conversation history |
| exit | Stop the chatbot |

## Execution

Set the Groq API key in PowerShell:

```powershell
$env:GROQ_API_KEY="YOUR_GROQ_API_KEY"
```

Run the program:

```bash
python task.py
```

## Sample Input

```text
You: Are eggless cakes available?
```

## Sample Output

```text
Chatbot:

Answer: Yes! All our cakes have eggless versions.

Next Step: Please let us know your preferred cake
flavor and size.
```

## Learning Outcomes

- Learned structured prompting.
- Understood input validation.
- Learned exception handling using try-except.
- Improved conversation management.
- Learned secure API key handling.
- Developed an improved AI chatbot.

## Status

Day-3 Task Completed Successfully.
