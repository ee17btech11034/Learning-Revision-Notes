from dotenv import load_dotenv
load_dotenv()

from pydantic import BaseModel, Field
from langchain_groq import ChatGroq
from langgraph.graph import StateGraph, START, END
# from langgraph.graph.message import add_messages
# from langgraph.checkpoint.memory import InMemorySaver
from typing import Literal

## Define State Schema
class FlowState(BaseModel):
    question: str = Field(description=:User Asked Question)
    category: Literal['coding', 'google_search', 'weather'] = Field(default="google_search")
    ans: str = Field(default="")

# we want structured output, so lets define schema for that
class QuestionCategory(BaseModel):
    category: Literal['coding', 'google_search', 'weather'] = Field(default="google_search", description="Question Category")




# llm
llm = ChatGroq(model="llama-3.3-70b-versatile")


# Agents
from langchain_community.utilities import GoogleSerperAPiIWrapper
from langchain.agents import create_agent


search = GoogleSerperAPIWrapper() # here also we can pass serper_api_key=""  in this
tools = [search.run]

google_agent = create_agent(
    model=llm,
    tools=tools,
    system_prompt="You are an agent and can search google for any question."
)



# weather agent 

@tool 
def get_weather(city:str):
    """It provides real time weather details for any city"""
    return f"Temp for {city} is 26.7C"

weather_agent = create_agent(
    model=llm,
    tools=[get_weather],
    system_prompt="You are an agent and can use tools to fetch the temperature."
)





## Nodes

def checkQuestionCategory(state:FlowState)->FlowState:
    # here we can use Jev or any other similar
    std_llm = llm.with_structured_output(QuestionCategory)
    res = std_llm.invoke(f"Provide the category of question: {state.question}. If you are not sure then give 'google_search' as category.")
    state.category = res.category
    return state
# flow = FlowState(question="what is temp today?")
# checkQuestionCategory(flow) # for testing


def route(state:FlowState)-> Literal['coding', 'google_search', 'weather']:
    return state.category

def codingNode(state:FlowState)->FlowState:
    res = llm.invoke(f"you are an coding expert. Answer the question: {state.question}")
    state.ans = res.content
    return state

def weatherNode(state:FlowState)->FlowState:
    # Here we will have to do tool calling
    # state.ans = "Weather Node"

    res = weather_agent.invoke(
        {"messages":[
            {"role":"user", "content":state.question}
        ]})
    state.ans = res["messages"][-1].content
    return state


def googleSearchNode(state:FlowState)->FlowState:
    # Here we will have to do tool calling
    # state.ans = "Google Search Node"

    res = google_agent.invoke(
            {"messages":[
                {"role":"user", "content":state.question}
            ]})
    state.ans = res["messages"][-1].content

    return state



# graph
graph = StateGraph(FlowState)

# add nodes
graph.add_node("check_que_category", checkQuestionCategory)
graph.add_node("coding", codingNode)# these names must be same as route is returning --> *****
graph.add_node("weather", weatherNode)
graph.add_node("google_search", googleSearchNode)


# Edges
graph.add_edge(START, "check_que_category")
graph.add_conditional_edges("check_que_category", route)
graph.add_edge("coding", END)
graph.add_edge("weather", END)
graph.add_edge("google_search", END)

# compile
graph = graph.compile()



##3 Visualize
from IPython import Image
Image(graph.get_graph().draw_mermaid_png())



res = graph.invoke({"question":"What is address of apple ?"})


print(res["messages"][-1].content)