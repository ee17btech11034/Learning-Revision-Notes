from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI


load_dotenv()

llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash")


#####################         Single question
# que = "Who is HM of India ?"

# result = llm.invoke(que)

# print(result.content)


####################               Questions in loop
while(True):
    query = input("please ask: ")

    if query.lower() in ["quit", "exit", "bye"]:
        print("Goodbye....")
        break

    result = llm.invoke(query)

    print("AI: ", result.content)