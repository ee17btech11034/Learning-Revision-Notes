from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_chroma import Chroma




load_dotenv()

#### load  document
loader = PyPDFLoader("./abc.pdf")
docs = loader.load()



### split into chunks
splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
splitted_data = splitter.split_documents(docs) # use ".split_text() if docs are simple strings"


##### 
embeddings = OpenAIEmbeddings(model="text-embedding-3-large")

vector_store = Chroma.from_documents(
    documents=splitted_data,
    embedding=embeddings,
) # stored in vector_store





################################### Agent
from langchain.tools import tool
from langchain.agents import create_agent



## Tools
@tool
def retriever_tool(query:str):
    """
        This tool can help you to retrieve the relevant data of the PDF Documents, and the documents have details about ML course.
    """

    docs = vector_store.similarity_search(query=query, k = 4)
    # print("Tool called: ", query)

    context = ""
    for doc in docs:
        context += doc.page_content + "\n"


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

