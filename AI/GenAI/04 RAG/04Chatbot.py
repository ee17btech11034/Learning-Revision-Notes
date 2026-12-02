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






#### simlarity Search
query = "Machine Learning and Data Science"

data = vector_store.similarity_search(query=query)

context = ""
for doc in data:
    context += doc.page_content + "\n"
    # all k pages doc is stored in one




## provide these to LLM
llm = ChatOpenAI(model="gpt-5")

res = llm.invoke(f"""Can you provide the anser based on context: {context}. \n query is: {query}""")

print(res.content)













#############################################
# Let's use Chaining for the above
# Chain ==> Context_generate | prompt | llm | strOut parcer

def get_context(query:str):
    data = vector_store.similarity_search(query=query)
    context = ""
    for doc in data:
        context += doc.page_content + "\n"

    return {
        "context": context,
        "query": query
    }


from langchain_core.prompts import PromptTemplate

prompt = PromptTemplate.from_template("""
        You are a helpful assistant and provide answers based on the context for user's question. If you do not know the answer then say " I do not know". 
        context: {context}
        question: {query}
""")



rag_chain = get_context | prompt | llm 


res = rag_chain.invoke("Provide query")