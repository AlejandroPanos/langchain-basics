from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI

load_dotenv()

llm = ChatOpenAI(model="gpt-6-luna")

chat_prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "Eres un experto en traducción de español a inglés."),
        ("human", "Traduce el siguiente texto al inglés:\n\n{texto}"),
    ]
)

messages = chat_prompt.invoke({"texto": "Buenos días. ¿Cómo estás?"})
response = llm.invoke(messages)
print(response.content)
