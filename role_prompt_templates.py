from langchain_core.prompts import (
    ChatPromptTemplate,
    SystemMessagePromptTemplate,
    HumanMessagePromptTemplate,
)
from dotenv import load_dotenv

load_dotenv()

system_template = SystemMessagePromptTemplate.from_template(
    "Eres un {role} especializado en {topic}. Responde en {tone}."
)

human_template = HumanMessagePromptTemplate.from_template(
    "Mi pregunta sobre {topic} es: {question}"
)

chat_prompt = ChatPromptTemplate.from_messages(
    [
        system_template,
        human_template,
    ]
)

messages = chat_prompt.format_messages(
    role="experto",
    topic="madera",
    tone="formal",
    question="¿Cuál es el tratamiento recomendado para la madera?",
)
