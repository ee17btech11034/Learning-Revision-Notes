from dotenv import load_dotenv
load_dotenv()


# Parts we need to do is ==> DB, llm, tools, create_agent, system_prompt

from langchain_community.utilities import SQLDatabase
from langchain_groq import ChatGroq
from langchain.agents import create_agent
from langchain_community.agent_toolkits import SQLDatabaseToolkit # provide prebuild tools to cmmunicate with DB.
from langgraph.checkpoint.memory import InMemorySaver
import streamlit as st

db = SQLDatabase.from_uri("sqlite:///my_task.db") # in this folder it will create this db file

# query to create db
db.run("""
    CREATE TABLE IF NOT EXISTS tasks (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        description TEXT,
        status TEXT CHECK (status IN ('pending', 'in_progress', 'completed')) DEFAULT 'pending',
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );
""")


## llm
llm = ChatGroq(model="openai/gpt-oss-20b")


## tools
toolkit = SQLDatabaseToolkit(db=db, llm=llm)

tools = toolkit.get_tools()  # provide list of all the tools
# it has tools that will generate query and can validate the query as well (using SELECT)


## memory
# memory = InMemorySaver() --> make this in agent itself so will be better as cache


## system prompt
# check https://www.youtube.com/watch?v=KEwTJSsvQI0&list=PLUhY5ME1VdItcTMnzYakPdYJWorU6IdKk&index=19 at 18.07

system_prompt = """You are an assistant."""



## agent
# Now it will not refresh this functon and memory will be intact
@st.cache_resource
def get_agent():
    agent = create_agent(
        model = llm,
        tools = tools,
        checkpointer=InMemorySaver(),
        system_prompt=system_prompt
        )
    return agent
agent = get_agent()


st.subheader("Taskbot - Manage todos")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    st.chat_message(message["role"]).markdown(message.content)


prompt = st.chat_input("Ask me to manage your tasks?")
if prompt:
    st.chat_message("user").markdown(prompt)
    st.session_state.messages.append({"role":"user", "content":prompt})
    if prompt.lower() in ["exit", "bye", "goodbye", "quit"]:
        exit()

    # show some animation while it takes time to perform action.
    with st.chat_message("ai"):
        with st.spinner("Processing..."):
            res = agent.invoke(
                {"messages": [{"role":"user", "content":prompt}]},
                {"configurable":{"thread_id": "1"}}
            )

            result = res["messages"][-1].content
            st.markdown(result)
            st.session_state.messages.append({"role":"ai", "content":result})
            print("AI: ", result)