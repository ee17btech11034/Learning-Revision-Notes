from dotenv import load_dotenv
load_dotenv()

from pydantic import BaseModel
from langchain_groq import ChatGroq
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
from langgraph.checkpoint.memory import InMemorySaver
from typing import Annotated

## Define State Schema
class ChatState(BaseModel):
    messages: Annotated[list, add_messages]

# this annoted tells that we will append messages so that it will work like history


# llm
llm = ChatGroq(model="openai/gpt-oss-20b")


## Nodes

def chatBotnode(state:ChatState) -> ChatState:
    res = llm.invoke(state.messages)
    state.messages = [res] # it will append automatically bcz of add_message in annoted
    return state


## Memory
memory = InMemorySaver()


# graph
graph = StateGraph(ChatState)

# add nodes
graph.add_node("chatBot", chatBotnode)


# Edges
graph.add_edge(START, "chatBot")
graph.add_edge("chatBot", END)

# compile
graph = graph.compile(checkpointer=memory)



##3 Visualize
from IPython import Image
Image(graph.get_graph().draw_mermaid_png())


# res = graph.invoke(
#     {"messages":[
#         {"role":"user", "content":"Hello"}
#         ]
#     },
#     {"configurable":{"thread_id":"1"}}
# )



## above is also correct
initialState = {"messages":
        [
            {"role":"user", "content":"Hello"}
        ]
    }

config = {"configurable":{"thread_id":"1"}}


res = graph.invoke(
    initialState,
    config
)


print(res["messages"][-1].content)