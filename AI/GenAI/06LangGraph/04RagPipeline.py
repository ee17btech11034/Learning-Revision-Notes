from dotenv import load_dotenv
load_dotenv()


from langchain_community.document_loaders import PyPDFLoader 
from langchain_community.vectorstores import InMemoryStore
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_groq import ChatGroq


from pydantic import BaseModel, Field
from typing import List
from langgraph.graph import StateGraph, START, END



## 1: Load the document
loader = PyPDFLoader("../data.pdf")
docs = loader.load()


## 2. Split into chunks
splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
splitted_docs = splitter.split_documents(docs)


## 3. Embeddings and Vector DB
embed = OpenAIEmbeddings(model="text-embedding-3-large")

vector_store = InMemoryStore.from_documents(
                    documents = splitted_docs
                    embedding = embed
            )


############## Now store is completed.


## Lets create for user questions
 

### 1. initial state & Define LLM
class RagState(BaseModel):
    question: str = Field(description="User question")
    documents: list = Field(description="k most relatable documents", default=[])
    context : str = Field(description="Context data for user question", default="")
    answer: str = Field(description="final answer", default="")


llm = ChatGroq(model="openai/gpt-oss-20b")


### 2. Nodes
# Question --> Retrive --> Context --> generate --> end 

def retrieve_node(state:RagState) -> RagState:
    docs = vector_store.similarity_search(query=state.question, k=3)
    state.documents = docs
    return state

def create_context(state:RagState) -> RagState:
    context = ""

    for doc in state.documents:
        context += doc.page_content + "\n\n"

    state.context = context
    return state

def generate_node(state:RagState)->RagState:
    prompt = f"""
                You are assistant and provide the anser for user question based on provided context. 
                If you do not find the relevent answer then just say 'I do not know.'.
                Context is: {state.context};
                Question is: {state.question}
            """
    res = llm.invoke(prompt)
    state.answer = res.content
    return state



### Graph creation
graph = StateGraph(RagState)

graph.add_node("retrieve_node", retrieve_node)
graph.add_node("create_context", create_context)
graph.add_node("generate_node", generate_node)


### Edges
graph.add_edge(START, "retrieve_node")
graph.add_edge("retrieve_node", "create_context")
graph.add_edge("create_context", "generate_node")
graph.add_edge("generate_node", END)



# draw graph
from IPython.display import Image
Image(graph.get_graph().draw_mermaid_png())


