from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader, PyPDFDirectoryLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_community.vectorStores import InMemoryVectorStore
from langchain.tools import tool
from langchain.agents import create_agent
import streamlit as st



load_dotenv()


#### data in st session
if "document_uploaded" not in st.session_state:
    st.session_state.document_uploaded = False

if "agent" not in st.session_state:
    st.session_state.agent = None

if "vector_store" not in st.session_state:
    st.session_state.vector_store = None

if "messages" not in st.session_state:
    st.session_state.messages = []




def process_document(folderpath:str):
    #### load  document
    # loader = PyPDFLoader(filepath)
    loader = PyPDFDirectoryLoader(folderpath)
    docs = loader.load()



    ### split into chunks
    splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    splitted_data = splitter.split_documents(docs) # use ".split_text() if docs are simple strings"


    ##### 
    embeddings = OpenAIEmbeddings(model="text-embedding-3-large")

    vector_db = InMemoryVectorStore.from_documents(
        documents=splitted_data,
        embedding=embeddings,
    ) # stored in vector_store





################################### Agent




## Tools
@tool
def retriever_tool(query:str):
    """
        This tool can help you to retrieve the relevant data of the PDF Documents, and the documents have details about ML course.
    """

    docs = vector_db.similarity_search(query=query, k = 3)
    # print("Tool called: ", query)

    context = ""
    for doc in docs:
        context += doc.page_content + "\n\n"
    return context


llm = ChatOpenAI(model="gpt-5")

system_prompt = """
    You are a helpful assistant and provide answers using Tools such that 'retrieval_tool', etc. for user's question. If you do not know the answer then say " I do not know".
"""

agent = create_agent(
    model=llm,
    tools=[retriever_tool],
    system_prompt=system_prompt
)


query = "What is the name of AI Course and fee for DSA Course?"

response = agent.invoke(
    {"messages":[{"role":"user", "content":query}]}
)

result = response["messages"][-1].content






### Upload UI
if not st.session_state.document_uploaded:
    uploaded = st.file_uploader(
                    label="Select PDF files", 
                    type=["pdf"],
                    accept_multiple_files = True
                )
    if uploaded:
        with st.spinner("Processing..."):
            path = "./doc_files/"
            for file in uploaded:
                with open(path + file.name, "wb") as f:
                    f.write(file=getvalue())  #means uploaded file ko locally save karo
            


### Chat UI