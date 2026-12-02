# here we can see the doc for groq: https://docs.langchain.com/oss/python/integrations/chat

# install: https://docs.langchain.com/oss/python/integrations/chat/groq

from dotenv import load_dotenv

load_dotenv()

from langchain_groq import ChatGroq

llm = ChatGroq(model="openai/gpt-oss-20b")
res = llm.ivoke("query")