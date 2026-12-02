from langchain_ollama import ChatOllama

llm = ChatOllama(model="gemma3:1b") # put the model you have downloaded

res = llm.invoke("Hello") # it simply pulls the model from your own machine (if downloaded).
print(res.content)