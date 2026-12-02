from dotenv import load_dotenv
from langchain_community.utilities import GoogleSerperAPIWrapper
from langchain_groq import ChatGroq
from langchain.agents import create_agent
from langgraph.checkpoint.memory import MemorySaver
import streamlit as st



load_dotenv()

llm = ChatGroq(model="openai/gpt-oss-20b")

search = GoogleSerperAPIWrapper()
tools = [search.run]

memory = MemorySaver()

agent = create_agent(
    model=llm,
    tools=tools,
    checkpointer=memory,
    system_prompt="You are an amaging AI assistant and can search on google as well."
)





### Webb interface
st.subheader("QuickSol")

query = st.chat_input("Ask anything ?")

if (query):
    st.chat_message("user").markdown(query)


    res = agent.invoke({
        "messages":[
            {"role":"user", "content":query}
        ]},
        "configurable": {"thread_id":"1"}  # thread id is like session id. ki is id ke liye sari chats ko wo ek hi prompt ke parts maangega. if can be anything like name or anything.
    )

    ans = res["messages"][-1].content
    st.chat_message("ai").markdown(ans)






#####
# st.session_state.memory = MemorySaver() # if whole server is getting restart then again it will be created new so lets put a condition

if "memory" not in st.session_state:
    st.session_state.memory = MemorySaver() 


agent = create_agent(
    model=llm,
    tools=tools,
    checkpointer=st.session_state.memory,
    system_prompt="You are an amaging AI assistant and can search on google as well."
)`


##############
# Now issue is old question will be overriddn ion page and will disappear from screen.`

if "memory" not in st.session_state:
    st.session_state.memory = MemorySaver() 
    st.session_state.history = []

for message in st.session_state.history:
    role = message["role"]
    content = message("content")
    st.chat_message(role).markdown(content)

if (query):
    st.chat_message("user").markdown(query)

    st.session_state.history.append({"role":"user", "content":query})
    res = agent.invoke({
        "messages":[
            {"role":"user", "content":query}
        ]},
        "configurable": {"thread_id":"1"}  # thread id is like session id. ki is id ke liye sari chats ko wo ek hi prompt ke parts maangega. if can be anything like name or anything.
    )

    ans = res["messages"][-1].content
    st.chat_message("ai").markdown(ans)
    st.session_state.history.append({"role":"ai", "content":ans})




################
# Now we can make it better as we can stream the agent response.

llm = ChatGroq(model="openai/gpt-oss-20b", streaming=True)





if (query):
    st.chat_message("user").markdown(query)

    st.session_state.history.append({"role":"user", "content":query})
    res = agent.stream({
        "messages":[
            {"role":"user", "content":query}
        ]},
        {"configurable": {"thread_id":"1"}},  # thread id is like session id. ki is id ke liye sari chats ko wo ek hi prompt ke parts maangega. if can be anything like name or anything.
        stream_mode="messages"
    )

    ai_container = st.chat_message("ai") # creating a container so that it will be easy to fill the container then updatiing the page

    with ai_container:
        space = st.empty() # creating a reference for container
        msg = ""
        for chunk in res:
            msg = msg + chunk[0].content
            space.write(msg)
    
        st.session_state.history.append({"role":"ai", "content":msg})