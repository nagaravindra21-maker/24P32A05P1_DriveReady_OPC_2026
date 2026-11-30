# Day-2: Conversational AI Chatbot with Memory

## Project Name
Sweet Crumbs Home Bakery Chatbot

## Objective
To upgrade the Day-1 basic LLM chatbot by adding conversation memory and continuous user interaction using Python, LangChain and Groq API.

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

1. Continuous user interaction.
2. Maintains conversation history.
3. Remembers previous questions and answers during the session.
4. Allows users to clear conversation history.
5. Supports exit command.
6. Uses Groq LLM for generating responses.

## Implementation

1. Import required libraries.
2. Get the Groq API key securely from environment variables.
3. Initialize the ChatGroq model.
4. Create a system prompt.
5. Create a list to store conversation history.
6. Send previous messages along with new questions.
7. Store AI responses in conversation history.
8. Run the chatbot continuously using a while loop.

## Commands

| Command | Description |
|---|---|
| `exit` | Stop the chatbot |
| `clear` | Clear conversation history |

## Execution

Set your Groq API key in PowerShell:

```powershell
$env:GROQ_API_KEY="YOUR_GROQ_API_KEY"
```

Run the program:

```bash
python task.py
```

## Sample Interaction

**Input:**

```text
You: What cakes do you offer?
```

**Output:**

```text
Chatbot: We offer freshly baked cakes with eggless
versions available. Please let us know your preferred
flavor and size.
```

**Follow-up Input:**

```text
You: Are eggless cakes available?
```

**Output:**

```text
Chatbot: Yes! All our cakes have eggless versions.
```

## Learning Outcomes

- Learned conversation history.
- Understood how chatbot memory works.
- Learned continuous user interaction.
- Used Python lists to store messages.
- Improved the Day-1 LLM chatbot.

## Status

Day-2 Task Completed Successfully.
