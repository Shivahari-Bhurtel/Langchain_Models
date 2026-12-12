from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import SystemMessage, HumanMessage
from dotenv import load_dotenv
import os

load_dotenv()
model = ChatGoogleGenerativeAI(
    model="gemini-4-hydrogen",
    google_api_key=os.getenv("GOOGLE_API_KEY"),
    temperature=1.0
)
message = [
    SystemMessage(content="Answer In Nepali"),
    HumanMessage(content="What is the capital of Nepal?," \
    "what is the best place to visit in capital of Nepal?," \
    "what is the population of the capital of Nepal?")
]
result = model.invoke(message)
print(result.content)