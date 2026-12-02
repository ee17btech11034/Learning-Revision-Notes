
from langgraph.checkpoint.memory import MemorySaver



agent = create_agent(
    model=llm,
    tools=[search.run],
    system_prompt="You are an agent and can search for any question on google",
    checkpointer=MemorySaver() # it uses computer memory
)

question = "question"
res = agent.invoke({
    "messages":[
        {"role":"user", "content":question}
    ]},
    "configurable": {"thread_id":"1"}  # thread id is like session id. ki is id ke liye sari chats ko wo ek hi prompt ke parts maangega. if can be anything like name or anything.
)

# thread_id is changes and it will say new conversation has started.