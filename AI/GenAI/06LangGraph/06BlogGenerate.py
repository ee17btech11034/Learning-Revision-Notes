from dotenv import load_dotenv
load_dotenv()


# from langchain_community.document_loaders import PyPDFLoader 
from langchain_community.vectorstores import InMemoryStore
# from langchain_text_splitters import RecursiveCharacterTextSplitter
# from langchain_openai import OpenAIEmbeddings
from langchain_groq import ChatGroq
import os
from pydantic import BaseModel, Field
from typing import Literal
from langgraph.graph import StateGraph, START, END
from langgraph.types import interrupt, Command
from langgraph.checkpoint.memory import InMemorySaver
from langchain_core.prompts import ChatPromptTemplate



# 1. state
class BlogState(BaseModel):
    ## User Input
    topic : str = Field(description="user topic", default="")
    audience : str = Field(description="topic audience/consumer", default="general readers")

    ## Researcher Output
    research: str = Field(description="research about topic", default="")
    research_feedback: str = Field(description="Human feedback about research", default="")

    ### Writer Output
    writeup: str = Field(description="blog about reaearch topic", default="")
    writeup_feedback: str = Field(description="Human feedback about writeup blog", default="")
    
    ### Editor Output
    final_blog: str = Field(description="final blog", default="")

    ### Metadata
    revision_count: int = Field(description="Revision Count/limit", default="")


# 2. LLM
def get_llm(model_name:str = "openai/gpt-oss-20b", temperature:float = 0.5):
    api_key = os.getenv("GROQ_API_KEY")
    llm = ChatGroq(model=model_name, temperature=temperature, api_key=api_key)
    return llm

# 3. Research agent
RESEARCHER_PROMPT = ChatPromptTemplate.from_messages(
                       [
                           {"role": "system", 
                            "content": """
                                        You are research agent. Given the blog topic and target audience.
                                        produce a clear, structure research outline. Include: \n
                                        1. 5-7 key points the blog should cover.\n
                                        2. important facts, stats, or examples for each point. \n
                                        3. Suggested angle or hook \n

                                        be concise. Use bullet points. Do not write the full blog yet.
                                    """
                            },
                            {"role": "user",
                             "content": "Topic: {topic}, Audiemce: {audience}, {revision_hints}, write the research outline now." 
                            }
                       ] 
                    )

def researcher_agent(llm: ChatGroq, topic: str, audience: str, feedback: str = "") -> str:
    revision_hints = f"The Human provided this feedback on you previous research - please address it: {feedback}"
    if not feedback:
        revision_hints = "This is your first attempt."

    chain = RESEARCHER_PROMPT | llm 

    result = chain.invoke({
                "topic": topic,
                "audience": audience,
                "revision_hints": revision_hints
        })
    return result.content



# 4. writer agent
WRITER_PROMPT = ChatPromptTemplate.from_messages(
                       [
                           {"role": "system", 
                            "content": """
                                        You are a blog writer agent. Using the research notes provided, write a complete, engaging blog post.
                                        Rules:
                                            - Length: 500-800 words.
                                            - Structure: catchy title, intro hook, 3-5 sections with H2 headings, conclusion
                                            - Tone: Clear, friendly, suited to the target audience
                                            - use markdown formatting
                                            - Do not add a 'word count' line at the end.
                                    """
                            },
                            {"role": "user",
                             "content": """
                                            Topic: {topic},
                                            Audience: {audience},
                                            Research Notes: {research}

                                            {revision_hints}

                                            Write the full blog post now.
                                        """
                            }
                       ] 
                    )

def writer_agent(llm: ChatGroq, topic: str, audience: str, research:str, feedback: str = "") -> str:
    revision_hints = f"The Human provided this feedback on you previous draft and asked for these changes: {feedback}. Please pply these change during writing the blog."
    if not feedback:
        revision_hints = "This is your first attempt."

    chain = WRITER_PROMPT | llm 

    result = chain.invoke({
                "topic": topic,
                "audience": audience,
                "research": research
                "revision_hints": revision_hints
        })
    return result.content



# 5. Editor Agent

EDITOR_PROMPT = ChatPromptTemplate.from_messages(
                       [
                           {"role": "system", 
                            "content": """
                                        You are an Editor agent - the final quality gate before publishing.
                                        Take the draft and produce the final polished version. Successfully:
                                            - Fix grammer, spelling, and awkward phrasing
                                            - Tighten wordy sentences
                                            - Improve flow and transitions between sections
                                            - Make the title and intro more compelling if needed
                                            - keep the same structure and markdown formatting

                                        Output only the final polished blog post - no commentary.
                                    """
                            },
                            {"role": "user",
                             "content": """
                                            Topic: {topic},
                                            Draft: {draft},

                                            Return the published blog post.
                                        """
                            }
                       ] 
                    )

def editor_agent(llm: ChatGroq, topic: str, draft: str) -> str:

    chain = EDITOR_PROMPT | llm 

    result = chain.invoke({
                "topic": topic,
                "draft": draft,
        })
    return result.content



# 6. Graph
# from filename import classname/functionname name1, name2

MAX_REVISION = 3

### 6.1 Define Node
def researcher_node(state: BlogState) -> BlogState:
    """Researcher Agent generates (or revises) the research outline"""
    llm = get_llm()

    research_data = researcher_agent(
        llm = llm,
        topic = state.topic,
        audience = state.audience,
        feedback = state.research_feedback
    )
    state.research = research_data
    state.research_feedback = ""

    return state

def human_review_reseach_node(state: BlogState) -> BlogState:
    """Pause and ask the human to approve the research and send the feedback"""
    decision = interrupt({
        "stage": "researcher_review",
        "research": state.research,
        "instructions":(
            "Reply with 'approve' to continue to writing"
            "or describe what to change to send it back to the researcher."
        )
    }) # decision = interrupt(payload) --> can check in snap as well -> check the snap in last

    if isinstance(decision, dict):
        action = decision.get("action", "approve") # if "action" is empty then we assume it is approve
        feedback = decision.get("feedback", "")
    else:
        text = str(decision)
        action = "approve" if text.lower() in ["approve", "approved", "ok", "yes", "process", ""] else "revise"
        feedback = "" if (action == "approve")else text

    state.research_feedback = feedback
    return state

def writer_node(state: BlogState) -> BlogState:
    """Writer Agent produce the full draft blog (or revise it)"""
    llm = get_llm()
    
    draft_blog = writer_agent(
            llm = llm,
            topic = state.topic,
            audience = state.audience,
            research = state.research,
            feedback = state.writeup_feedback
    )
    state.writeup = draft_blog # we can use draft than writup
    state.writeup_feedback = ""
    
    return state


def human_review_draft_node(state: BlogState) -> BlogState:
    """Pause and ask the human to approve the blog draft and send the feedback"""
    decision = interrupt({
        "stage": "draft_review",
        "draft": state.writeup,
        "instructions":(
            "Reply with 'approve' to continue to send to editor"
            "or describe what to change to send it back to the writer."
        )
    })

    if isinstance(decision, dict):
        action = decision.get("action", "approve") # if "action" is empty then we assume it is approve
        feedback = decision.get("feedback", "")
    else:
        text = str(decision)
        action = "approve" if text.lower() in ["approve", "approved", "ok", "yes", "process", ""] else "revise"
        feedback = "" if (action == "approve")else text

    state.writeup_feedback = feedback
    return state

def editor_node(state: BlogState) -> BlogState:
    """Editor Agent produce the final blog"""
    llm = get_llm()
    
    final_blog = editor_agent(
            llm = llm,
            topic = state.topic,
            draft = state.writeup
    )
    state.final_blog = final_blog
    
    return state


## 6.1.1 conditional edges
def route_after_research_review(state: BlogState) -> Literal["researcher", "writer"]:
    if (state.research_feedback):
        return "researcher"
    else:
        return "writer"

def route_after_draft_review(state: BlogState) -> Literal["editor", "writer"]:
    if (state.writeup_feedback and (state.revision_count < MAX_REVISION)):
        return "writer"
    else:
        return "editor"


# 6.2 Build and compile the graph
def build_blog_graph():
    builder = StateGraph(BlogState)

    ## add nodes
    builder.add_node("researcher", researcher_node)
    builder.add_node("review_research", human_review_reseach_node)

    builder.add_node("writer", writer_node)
    builder.add_node("review_draft", human_review_draft_node)
    
    builder.add_node("editor", editor_node)


    ## add edges
    builder.add_edge(START, "researcher")
    builder.add_edge("researcher", "review_research")
    builder.add_conditional_edges("review_research", route_after_research_review)

    builder.add_edge("writer", "review_draft")
    builder.add_conditional_edges("review_draft", route_after_draft_review)

    builder.add_edge("editor", END)

    ## add conditional edges
    # builder.add_conditional_edges(
    #                                 "review_research", # entry
    #                                 route_after_research_review, # conditional edges
    #                                 {
    #                                     "researcher": "researcher",
    #                                     "writer": "writer"
    #                                 }
    #                               )

    # iska matlab hai ki agar kuch aur return kar rha hai and yaha ham nodes ko set krna chahe to wo bhi kar sakte hai.
    # if route_after_research_review ka output is "a" then "a":"b" tells ki "b" node par jao
    # if "c": "d" hai means c output hone par d ko return karo.

    graph = builder.compile(checkpointer=InMemorySaver())
    return graph


###### Use 
graph = build_blog_graph()
config = {"configurable": {"thread_id": "1"}}

# res = graph.invoke(
#                 {
#                     "query": "i want to send an email for holiday vacation, leave request for 15 dec to 5 jan, 2027."
#                 },
#                 config = config    
#             )

# print(res["draft"])

state = graph.invoke(
                {
                    "topic":"what is mcp in ai",
                    "audience":"ai and agentic ai developers",
                }
            )

snap = graph.get_status(config) # at any point is config ke liye status kya hai progress ka.

interrupt_payload = snap.interrupt[0].values  # it is same as interrupt payload as above.
stage = interrupt_payload.get("stage") # checking it as line no 192
research_outline = interrupt_payload.get("research")





# resume graph after interrupt or provide input to it.
state = graph.invoke(
    Command(
        resume = {
            "action": "approve",
            "feedback": ""
        }
    ),
    config = config
)