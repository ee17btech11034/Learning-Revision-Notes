from pydantic import BaseModel
from langgraph.graph import StateGraph, START, END


class GreetState(BaseModel):
    message:str = ""

graph = StateGraph(GreetState) # StateGraph class ka obj banaya


##### Node
def Greet(state:GreetState) -> GreetState: # Node ko state hi pass hoti hai and state hi return karta hai
    state.message = "Hello"
    return state


graph.add_node("greet", Greet) # node name and Node --> names are used to identify


## Edges

graph.add_edge(START, "greet")
graph.add_edge("greet", END)






###### Compile Graph--> convert it in executable form
final_graph = graph.compile()


## invoke
res = final_graph.invoke({"message": "Helllo"}) # data must be of GreetState dict.


print(res)



### Display image of Graph flow
from IPython.display import Image
Image(final_graph.get_graph().draw_mermaid_png())