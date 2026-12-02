# RAG (Retrieval Augmented Generation)

## Introduction
    - RAG in LLM is a technique that enhances LLMs by connecting them to external knowledge bases, allowing them to retrieve relevant, up-to-date info before generating answers, making responses more accurate, factual, and domain-specific, like giving an LLM an "open book" for answers instread of just relying on its internal training data.

    Why RAG:
        - We can fine tune LLM but it is costly than RAG.
        - If we want to give 1000 pages pdf to LLM then it won't be able to read it ful bcz of context window. Context window is limitation of words LLM accepts in a single chat. So, we use RAG.
        - The more prompt content more use of tokens and more costly.

    RAG Pipeline:
        - Document Loader (Data Loading)
                    |
                    V
        - Split the doc into chunks
                    |
                    V
        - Generate Vector Embeddings ( Numerical representation of data)
                    |
                    V
        - Vector DB (store in Vector DB)


        Above is one time Process. 
        "User Question" --> Generate Vector Embedding --> Find similar data in Vector DB (Similarity Search) --> Provide that to LLM --> LLM return the ans


## 1. Document Loader:
    - https://docs.langchain.com/oss/python/integrations/document_loaders
    - Each loader has its own API but langchain provides us 2 methods "load" or "lazy_load (large data ke liye)"
    - For web loader we can use 'WebBaseLoader' class.
    - For pdf load, "PyPDF' loader.
    - `pip install pypdf`

## 2. Split into Chunks (Text Splitters):
    - https://docs.langchain.com/oss/python/integrations/splitters
    - install: `langchain-text-splitters`


## 3. Vector Embeddings & Vector Databases:
    - Vector embeddings are dense, high-dimensional arrays of numbers (vectors) that translate words, phrases, sentences, or entire documents into a format that machine learning models and large language models (LLMs) can process.
    - Because computers only understand numbers rather than raw human language, vector embeddings map text into a mathematical coordinate space where the geometry and distance between points represent semantic meaning.
    - Semantic Search: Finding relevant documents based on meaning and intent rather than exact keyword matches (e.g., matching "how to reset my password" with "I forgot my login") using Cosine Angle.

    - https://docs.langchain.com/oss/python/integrations/embeddings
    - Simple tradition DBs provide simple word search (by id or some other exact keywords). But does not support semantic search. 
    - we need Vector DB to generate sementic results.

    - Vector Store: https://docs.langchain.com/oss/python/integrations/vectorstores
    - Langchain also provide inmemory store.
    - Here we will be using ChromaDb as it is begineer friendly and easy to learn.



## 4. RAG Based QnA Chatbot:
    - Creating this project


## 5. Agentic RAG Pipeline:
    - Suppose we have diffrent type of Data. Like We have Policy Data, Employee informations, internal teams data, internal docs data. 
    - Think for a question with data from multiple seperate departments. Like "Give me Raja's employee id and tell me the holiday policy for company". In simple RAG it will treat this as one query and generate embeddings and may lead to wrong answer. 
    - But Agent will divide this into seperate parts and ask for respective results.


## 6. Agentic with Streamlit:
    - we can take it on web using streamlit
    - Complete it again based on: https://www.youtube.com/watch?v=TcwF0Bd0nZs&list=PLUhY5ME1VdItcTMnzYakPdYJWorU6IdKk&index=26