# QnA Chatbot Project:

- 1. Created a simple file '01basic_main.py' with simple functions.

- 2. Create a full backend app:
    - install Streamlit (best for python ebvironment for frontned)
    - run this '02streamlit_qna_llm.py' file using `streamlit run 02streamlit_qna_llm.py`.

- 3. Memory:
    - In above, issue is standalone chat. 
    - we need to add memory to give LLm, context about previous or older chats.
    - we can make ai's output as prompt for next chat.

- 4. Structured Output:
    - Output of an AI chatbot is not structured. Like if we want tthe in a structured format Like "create a diff table when asking diff", "answer in JSOn format", etc.
    - Using Pydantic (works as data format / helps in defining Data types in python)
        - Field is for description that what type of data it will be acepting

- 5. Ollama:
    - It is a platform that provides free of cost llm.
    - we can install this in our machine as well.
    - If we install this in machine then we can run LangChain on top of ollama model.

- 6. Open Source LLM models using Groq:
    - Groq is a company that uses custom-designed Language Processing Unit (LPU) [similar to CPU, GPU, TPU] chip for running LLMs and that is much faster.
    - Groq is not LLM. 

- 7. Stream LLM responses in real-time like chatgpt:
    - send the ans to user in real time that completing the ans and then sending in one go.