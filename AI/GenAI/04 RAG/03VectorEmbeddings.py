from langchain_openai import OpenAIEmbeddings
# Using openaiembedding: https://docs.langchain.com/oss/python/integrations/embeddings/openai


embeddings = OpenAIEmbeddings(
    model="text-embedding-3-large",
    # With the `text-embedding-3` class
    # of models, you can specify the size
    # of the embeddings you want returned.
    # dimensions=1024
)

docs = ["a", "b", "c"]

# vector = embeddings.embed_documents([text1, text2])
vectors = embeddings.embed_documents(docs)
print(len(vectors))






### Vector Store
from langchain_chroma import Chroma


# vector_store = Chroma(
#     collection_name="example_collection",
#     embedding_function=embeddings,
#     persist_directory="./chroma_langchain_db",  # Where to save data locally, remove if not necessary
# )
vector_store = Chroma.from_texts(
    texts=docs,
    embedding_function=embeddings,
    persist_directory="./chroma_langchain_db",  # Where to save data locally, remove if not necessary
)




##### Retrieval
query = "Macine Learning"
res = vector_store.similarity_search(query=query) # this will search similar search result  --> bydefault k = 4.
res = vector_store.similarity_search(query=query, k=2) #top k results 