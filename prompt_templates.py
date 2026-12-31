from langchain_core.prompts import PromptTemplate

template = "Eres un experto en marketing. Sugiere un slogan creativo para el siguiente producto:\n\n{producto}"

prompt = PromptTemplate(template=template, input_variables=["producto"])

full_prompt = prompt.format(producto="Nuevo producto revolucionario")

print(full_prompt)
