from langchain_core.runnables import RunnableLambda

step_1 = RunnableLambda(lambda x: f"Numero: {x}")


def duplicate_text(x):
    return [x] * 2


step_2 = RunnableLambda(duplicate_text)

chain = step_1 | step_2

result = chain.invoke(5)
print(result)
