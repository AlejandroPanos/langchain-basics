from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate

load_dotenv()

llm = ChatOpenAI(model="gpt-6-luna")

template = PromptTemplate(
    input_variables=["nombre", "edad"],
    template="Saluda al usuario por su nombre.\nTiene {edad} años y su nombre es {nombre}",
)

chain = template | llm

respuesta = chain.invoke({"nombre": "John", "edad": 35})
print(respuesta.content)
