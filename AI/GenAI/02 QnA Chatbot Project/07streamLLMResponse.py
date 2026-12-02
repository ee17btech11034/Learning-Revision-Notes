from dotenv import load_dotenv

load_dotenv()


from langchain_openai import ChatOpenAi

llm = ChatOpenAi(model="gpt-4")

query = "What is one lineer function in python?"

res = llm.invoke(query)

res.content


## Here it is providing the complete answer and providing in one time, which some time shows wait time. 
## we want that to stream te ans. Like generate and send to the user.

llm = ChatOpenAi(model="gpt-4", streaming=True)
res = llm.stream(query) # it provides the generator
## If working in jupyter notebook and this line is in different row and below loop is in another then we will have to run this again. 
## Bcz loop complete hone par generator ki memory ko clean kar deta hai. *****************************************************************************

# to get the an, we need to iterate te generators.
for chunk in res:
    # print(chunk) # it will show the data word by word.
    print(res.content, end="")

