import os
from dotenv import load_dotenv
load_dotenv()


# ## 

from langchain_groq import ChatGroq


# ## Loading Groq Api Key

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
        raise ValueError("Api key not found")

# ## Loading LLM

llm = ChatGroq(model="openai/gpt-oss-20b" , api_key=api_key , max_tokens=500)

response = llm.invoke("Hi , How are you")
print(response.content)


