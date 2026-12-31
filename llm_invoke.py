from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv()

pregunta = "¿Cuál es la capital de Francia?"

llm = ChatOpenAI(model="gpt-6-luna")
respuesta = llm.invoke(pregunta)

print(respuesta.content)
