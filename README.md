# LangChain Basics

A basic Streamlit chatbot built with LangChain and OpenAI.

## Setup

Requires Python 3.12 or later. Install the project dependencies with [uv](https://docs.astral.sh/uv/):

```bash
uv sync
```

Create a `.env` file in the project root and add your OpenAI API key:

```env
OPENAI_API_KEY=your-openai-api-key
```

Keep your API key private and do not commit it.

## Run the chatbot

```bash
uv run streamlit run streamlit_chatbot.py
```

The `python-dotenv` dependency is imported in Python as `dotenv`, for example:
`from dotenv import load_dotenv`.