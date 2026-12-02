from dotenv import load_dotenv
from langchain_openai import ChatOpenAI


load_dotenv()



llm = ChatOpenAI(model="gpt-5")


text = "Hello, My name is Raj, email is raj@gmail.com and i am 25 years old."


# 
res = llm.invoke(f"Please give me only name and age from this text: {text}")

print(res.content) # it will give in str format name:Raj \n age:25, in this fashion. 
# if i want to fetc the name from it, then better I store this in dict format and get the data.



## Sol ==> Structured output
from pydantic import BaseModel, Field
class ResponseStructure(BaseModel):
    name:str = Field(description="Complete name")  # this str and int is accepted bcz of BaseModel
    email:str = Field(description="Email Address")
    age:int = Field(description="Age")

# now llm call will be 
structured_llm = llm.with_structured_output(ResponseStructure)

res = structured_llm.invoke(f"Please give me only name and age from this text: {text}")
print(type(res))

# res.name # -> this will work






## second is when we need structured output for multiple movies

from typing import List

class Movie(BaseModel):
    title:str = Field(description="Movie Title")
    year:str = Field(description="Movie Released Year")

class AllMovies(BaseModel):
    movies: List[Movie]


movie_llm = llm.with_structured_output(Movie)
movie_llm.invoke("Give me a Sci-fi movie")


movie_llm = llm.with_structured_output(AllMovies)
movie_llm.invoke("Give me 5 Sci-fi movie")