# Human in Loop
# we need inputs from human for more relability. 

#  Project:-> Create Email



from dotenv import load_dotenv
load_dotenv()


# from langchain_community.document_loaders import PyPDFLoader 
# from langchain_community.vectorstores import InMemoryStore
# from langchain_text_splitters import RecursiveCharacterTextSplitter
# from langchain_openai import OpenAIEmbeddings
from langchain_groq import ChatGroq

from pydantic import BaseModel, Field
from typing import Literal
from langgraph.graph import StateGraph, START, END
from langgraph.types import interrupt, Command
from langgraph.checkpoint.memory import InMemorySaver


# 1. initial State
class MailState(BaseModel):
    query: str = Field(description="User query", default="")
    draft: list = Field(description="drafts by ai", default=[])
    human_feedback : str = Field(description="Human Feedback", default="")
    final_response : str = Field(description="Final response", default="")

# 2. LLM creation
llm = ChatGroq(model="openai/gpt-oss-20b")


# 3. Nodes functions
def draftEmail(state:MailState) -> MailState:
    if state.human_feedback:
        draft = llm.invoke(f"""
                                Rewrite this draft email for {state.query} 
                                You have generated this mail: {state.draft},
                                Human Feedback to apply: {state.human_feedback}.

                            """).content
        # query must be first as llm gives priority to last so it may not read th last or with ess. 
    else:
        draft = llm.invoke(state.query).content
    
    state.draft = draft
    return state

def human_fb(state:MailState) -> MailState:
    feedback = interrupt({
        "draft_email": state.draft,
        "question": "Do you want to continue or re-write the mail ?"
    })
    fb = (feedback or "").strip().lower()
    if fb in ("approved", "ok", "yes"):
        state.human_feedback = ""
        return state
    else:
        state.human_feedback = feedback
        return state

def finalize(state:MailState) -> MailState:
    if (state.human_feedback):
        state.final_response = state.human_feedback
        return state
    else:
        print("Email sent successfully...")
        state.final_response = "Email sent"
        return state


def condition_route(state:MailState) -> Literal["draft", "finalize"]:
    if state.human_feedback:
        return "draft"
    else:
        return "finalize"

# 4. graph
graph = StateGraph(MailState)


# 5. Nodes
graph.add_node("draft", draftEmail)
graph.add_node("human_fb", human_fb)
graph.add_node("finalize", finalize)


# 6. Edges
graph.add_edge(START, "draft")
graph.add_edge("draft", "human_fb")
graph.add_conditional_edges("human_fb", condition_route)
graph.add_edge("finalize", END)


# 7. compile

graph = graph.compile(checkpointer=InMemorySaver()) # as HIL ke liye ye needed hai bcz how will we know the state when interrupted and restart again


# 8. Graph Image
from IPython.display import Image
Image(graph.get_graph().draw_mermaid_png())


# 9. config
config = {"configurable":{"thread_id":"1"}}

# 10. Invoke

res = graph.invoke({"query": " i want to send an email for travel leave request, dates will be 16 dec 2026 to 5 Jan 2027. "
                            "So, create a simple mail."
                    }, 
                   config=config
                )


# 11. Response from user 
res = graph.invoke(Command(resume="I do not want this email !"), config=config) # config tells that continue with this previous conversations.
res = graph.invoke(Command(resume="yes"), config=config) # now it will send
