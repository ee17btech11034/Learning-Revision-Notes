from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
import streamlit as st


load_dotenv()

llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash")

st.title("AskBuddy :::: AI QnA Bot")
st.markdown("My QnA bot with Langchain and Google Gemini!")

query = st.chat_input("Ask Anything...")





history = [] #[{"role":"user", "content":"what is day, today?"}]
while(True):
    query = input("User: ")

    if query.lower() in ["exit", "bye", "quit"]:
        break
    
    history.append({"role":"user", "content":query})

    res = llm.invoke(history)
    print(res.content)
    history.append({"role":"ai", "content":res.content})
