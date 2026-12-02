 # Google Search tool:
# https://docs.langchain.com/oss/python/integrations/tools#search
# or we can use any search tool as well.
# Here we will be using 'Google Serper'


# Put api key in env file
# SERPER_API_KEY=""

from dotenv import load_dotenv
from langchain_community.utilities import GoogleSerperAPIWrapper
from langchain_froq import ChatGroq
from langchain.agents import create_agent


load_dotenv()

llm = ChatGroq(model="openai/gpt-oss-20b")
search = GoogleSerperAPIWrapper() # it is an object of wrapper

# search.run(query) # search.run is the tool

agent = create_agent(
    model=llm,
    tools=[search.run],
    system_prompt="You are an agent and can search for any question on google"
)

question = "What is the address of google"

res = agent.invoke({
    "messages":[
        {"role":"user", "content":question}
    ]
})

res["messages"][-1].content