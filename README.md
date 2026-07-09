# Autonomous AI Agent using LangChain, FastAPI & Groq

## Project Overview

This project is an Autonomous AI Agent built using Python, FastAPI, LangChain, and Groq LLM.

The agent accepts a natural language request, automatically plans the required tasks, executes them, and generates a professionally formatted Microsoft Word (.docx) document.

The project demonstrates autonomous planning, tool orchestration, document generation, and REST API development.

---

## Features

- Autonomous task planning
- Multi-step execution
- Tool orchestration using LangChain
- Word (.docx) document generation
- FastAPI REST API
- Groq LLM integration
- Modular project architecture
- Environment variable support using .env

---

## Engineering Improvement

### Multi-Step Planning

The agent first analyzes the user's request and generates its own execution plan before executing any task.

Example:

User Request

Create a business proposal for an AI chatbot startup.

Generated Plan

1. Understand the request
2. Make reasonable assumptions
3. Generate the business proposal
4. Generate the Word document

This makes the system more autonomous and extensible compared to hardcoded workflows.

---

## Project Architecture

```

User Request

↓

FastAPI API

↓

Planner (LangChain + Groq)

↓

Execution Plan

↓

Executor

↓

LangChain Tools

↓

Document Generator

↓

Microsoft Word (.docx)

```

---

## Technologies Used

- Python
- FastAPI
- LangChain
- LangChain-Groq
- Groq LLM
- python-docx
- Pydantic
- python-dotenv

---

## Project Structure

```

autonomous-agent/

│
├── app/
│ ├── config.py
│ ├── planner.py
│ ├── executor.py
│ ├── tools.py
│ ├── word_generator.py
│ ├── models.py
│ └── main.py
│
├── output/
├── requirements.txt
├── README.md
├── .gitignore
└── .env

```

---

## Installation

### Clone Repository

```bash
git clone https://github.com/Dhanyadshetty/autonomous-ai-agent.git
```

### Navigate into Project

```bash
cd autonomous-ai-agent
```

### Create Virtual Environment

```bash
python -m venv .venv
```

### Activate Virtual Environment

Windows

```bash
.venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create a .env file

```
GROQ_API_KEY=your_groq_api_key
```

---

## Run the Application

```bash
uvicorn app.main:app --reload
```

Open

```
http://127.0.0.1:8000/docs
```

---

## API Endpoint

POST

```
/agent
```

Request

```json
{
  "request": "Create a business proposal for an AI chatbot startup."
}
```

Response

```json
{
  "tasks": [
    "...",
    "..."
  ],
  "document": "...",
  "assumptions": "...",
  "output_file": "output/document.docx"
}
```

---

## Sample Output

- Generated execution plan
- AI-generated business document
- Microsoft Word (.docx) file

---
