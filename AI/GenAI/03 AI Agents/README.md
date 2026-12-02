# AI Agents:

## Introduction:
    - LLM can only generate text, can not perform any other task.
    - LLM can not do APi call, can not access DB and fetch the data we ask for, can not do google search, can not do any work on my personal workspace, etc.
    - We define tools for specific tasks and provide these to machines. Tools are nothing but Python functions.


    - First LLm will check if it can answer the query with data it is trained on. If not, it will look for the respective tool.
    - once it gets the response from tool, it will provide the answer in natural language.


    Stages ==> Think (what user wants) --> Action (decide and call the tool) --> Observation (wait for tool and observe the ans,if correct then ok else again this loop).
    - This is called ReAct pattern ==> Reason + Action
    - This whole is an Agent. 
    - Agent consists of 3 things--> Prompt, LLM, Tool.

## Create Tools:
    - using '@tool' decrator.
    - function's doc string becomes tool's description, that helps the model understand when to use that.


## 2. Google Search Tool

## 3. Memory:
    - https://docs.langchain.com/oss/python/concepts/memory
    - We need to specify checkpoints to creaye memory.
    - memory is pasrt of langgraph.

## 4. Agent with Web
    - create agent with web app power.
    - First part me the moment we hit the enter after question whole server gets refresh and loose the old track. It recreates memory.
    - We can use Session state for this.

## 5. Task Manager Project using SQL:
    - Create an To do app with AI agent.
    - Using sql for this project 'sqldatabase toolkit' from langchain.


    - in part 1, it is simple CLI chat. 
    - But if we make it to web usin streamli then we can say for each query it refreshes the system and all memory is gone.
    - So, wrap this agent inside a method and cache that, so it won't reload that