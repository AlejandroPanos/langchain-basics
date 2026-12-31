from dotenv import load_dotenv
from pydantic import BaseModel, Field
from langchain_openai import ChatOpenAI

load_dotenv()


class Analysis(BaseModel):
    summary: str = Field(description="A brief summary of the analysis.")
    sentiment: str = Field(
        description="The sentiment of the analysis. Must be positive, negative, or neutral."
    )


llm = ChatOpenAI(model="gpt-6-luna", temperature=1)

# Create a structured output LLM using the Analysis model
structured_llm = llm.with_structured_output(Analysis)

trial_review = "The product is excellent and exceeded my expectations."

result = structured_llm.invoke(f"Analyze the following review: {trial_review}")
print(result.model_dump_json())
