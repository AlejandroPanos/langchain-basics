from langchain_core.messages import AIMessage, HumanMessage, SystemMessage
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder

chat_prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "Eres un experto en geografía que mantiene el contexto de la conversación.",
        ),
        MessagesPlaceholder(variable_name="history"),
        ("human", "{question}"),
    ]
)

history = [
    HumanMessage(content="Buenos días. ¿Cuál es la capital de España?"),
    AIMessage(content="La capital de España es Madrid."),
    HumanMessage(content="Gracias por la información."),
    AIMessage(content="De nada. ¿Hay algo más que quieras saber?"),
    HumanMessage(content="Sí, me gustaría saber cuál es la moneda de España."),
    AIMessage(content="La moneda de España es el euro."),
]

messages = chat_prompt.format_messages(
    history=history,
    question="¿Cuál es la capital de Francia y quñe tipo de arquitectura tiene principalmente?",
)

for m in messages:
    print(m.content)
