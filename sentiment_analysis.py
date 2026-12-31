from langchain_openai import ChatOpenAI
from langchain_core.runnables import RunnableLambda, RunnableParallel
from dotenv import load_dotenv
import json

load_dotenv()

# Crear el llm
llm = ChatOpenAI(model="gpt-6-luna")


# Limpiar espacios y limitar a 500
def clean_text(text):
    """Limpia los espacios en blanco al inicio y al final del texto y limita la longitud a 500 caracteres."""
    return text.strip()[:500]


clean_text_runnable = RunnableLambda(clean_text)


# Generación de resumen
def generate_summary(text):
    """Genera un resumen del texto utilizando el LLM."""
    prompt = f"Resume el siguiente texto:\n\n{text}"
    response = llm.invoke(prompt)
    return response.content


summary_branch = RunnableLambda(generate_summary)


def analyze_sentiment(text):
    """Analiza el sentimiento del texto utilizando el LLM."""
    prompt = f"""Analiza el sentimiento del siguiente texto clasificándolo como positivo, negativo o neutro:\n\n{text}
    Responde solo en JSON estructurado como el siguiente:
    {{
        "sentiment": "positivo|negativo|neutral",
        "confidence": "0.0",
        "reason": "justificación del sentimiento"
    }}
    """
    response = llm.invoke(prompt)
    return json.loads(response.content)


sentiment_branch = RunnableLambda(analyze_sentiment)


def merge_results(data):
    """Combina los resultados del análisis de sentimiento con los datos originales."""
    return {
        "resumen": data["resumen"],
        "sentiment": data["sentiment_data"]["sentiment"],
        "reason": data["sentiment_data"]["reason"],
        "confidence": data["sentiment_data"]["confidence"],
    }


merger = RunnableLambda(merge_results)

parallel_analysis = RunnableParallel(
    {"resumen": summary_branch, "sentiment_data": sentiment_branch}
)


chain = clean_text_runnable | parallel_analysis | merger

reviews_batch = [
    "Me encanta este producto, es fantástico y superó mis expectativas.",
    "No me gustó, la calidad es muy mala y no vale la pena.",
    "Es un producto aceptable, cumple con lo que promete pero nada más.",
    "Este producto es increíble, lo recomiendo a todos mis amigos.",
    "No recomendaría este producto, no cumplió con mis expectativas.",
]

batch_result = chain.batch(reviews_batch)
print(batch_result)
