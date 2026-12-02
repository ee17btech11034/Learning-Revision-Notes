from dotenv import load_dotenv
from langchain_core.tools import tool

load_dotenv()


## Tool define 
@tool
def add_number(a:int, b:int) -> int:
    """
        It will return the sum of two numbers.

        Args:
            a : First Number/Argument
            b : Second Number
    """
    return (a + b)

add_number.invoke({"a":12, "b":36})


@tool
def multiply_number(a:int, b:int) -> int:
    """
        It will return the sum of two numbers.

        Args:
            a : First Number/Argument
            b : Second Number
    """
    return (a * b)

multiply_number.invoke({"a":12, "b":36})






## Tool in LLM

from langchain_openai import ChatOpenAI
from langchain.agents import create_agent


llm = ChatOpenAI(model="gpt-4")


# agent = create_agent(
#                 model=llm,
#                 tools=[all tools],
#                 system_prompt=""
# )
agent = create_agent(
                model=llm,
                tools=[add_number, multiply_number],
                system_prompt="You are a math teach, and always use tools for calculation."
        )


res = agent.invoke({
                "messages":[
                    {"role":"user", "content":"what is 2 + 3 ?"}
                ]
            })

print(res) # it is a dictionary
res["messages"] # it will give list of objects --> Here we can see 'tool_call' section in this.


# out of all these messages we need te last message. as it is ans from llm.
print(res["messages"][-1].content)