from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os

load_dotenv()
model = ChatGroq(
    model="openai/gpt-oss-120b",
      temperature=1.0,
      max_tokens=1024
)
result = model.invoke("What is the capital of Nepal?," \
"what is the best place to visit in capital of Nepal?," \
"what is the population of the capital of Nepal?")

print(result.content)