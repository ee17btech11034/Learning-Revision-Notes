from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
import streamlit as st


load_dotenv()

llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash")

st.title("AskBuddy :::: AI QnA Bot")
st.markdown("My QnA bot with Langchain and Google Gemini!")

query = st.chat_input("Ask Anything...")
# print(query)

"""

if query:
    st.chat_message("user").markdown(query)
    res = llm.invoke(query)

    st.chat_message("ai").markdown(res.content)

# The issue here is when send new message then old will be deleted.    
# To do this, we use browser's "Session State" as storage.
# session_state streamlit ka backend storage data hai.
"""


if "messages" not in st.session_state:
    st.session_state.messages = [] # session state banao if no message

for message in st.session_state.messages: # we did print old message here. and new ones will be added in below code.
    role = message["role"]
    content = message["content"]
    st.chat_message(role).markdown(content)


if query:
    st.session_state.messages.append({"role":"user", "content":query}) # session_state me add kr diyya
    st.chat_message("user").markdown(query)
    res = llm.invoke(query)

    st.chat_message("ai").markdown(res.content)
    st.session_state.messages.append({"role":"ai", "content":res.content}) # session_state me add kr diyya


# Here we can show the older messages in chat but LLm has no idea or context about older chats.
# So, we need to add memory to it.