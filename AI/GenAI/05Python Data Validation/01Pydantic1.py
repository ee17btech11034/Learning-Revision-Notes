# pydantic 
# As python doesnot have default Data validation. Link: https://pydantic.dev/docs/validation/dev/get-started/ 


class User:
    name = ""
    email = ""
    age = 0

user1 = User()
user1.age = "abc" 
print(user1.age) # it won't theought he error but I want error as Data validation needs to be done.


from pydantic import BaseModel

class User2(BaseModel):
    name :str = ""
    age : int = 0 # it is like default val

# user1 = User2() # will throw error as name and age is mendatory now.
user2 = User2(name="Raj", age=23)
print(user2) # object of user2 class





####   Field Validation #########
from pydantic import Field

class User3(BaseModel):
    name :str = Field(max_length=10, description="Name of User")
    age : int = Field(gt=0, lt=100)




#### Multiple class Validation
class Product(BaseModel):
    title: str
    des:str = Field(min_length=10)
    price: int = Field(gt=100, lt=1000)


class Order(BaseModel):
    id: str = Field(min_length=6, max_length=12)
    product: Product

# Here product in Order class is an type of Product class

order1 = Order(id="1234", product={title="p1", des="3gvdidvvcjevcev", price=123}) # here either pass args in dict or instance of product class




### List 
from typing import List 

class Carts(BaseModel):
    id: str
    items: list[Product]
    comment: str = Field(default="no comment")


cart1 = Carts(id="12", iems=[product1, product2])





### Annotated ###
# Helps to create common custom validator that we can use on multiple places
from typing import Annotated

# commonValidator = Annotated[data-type, ruke that we want to implement]
# commonValidator = Annotated[List[Products], "Common"]
commonValidator = Annotated[List[Product], Field(default=[], description="common custom")]

class cc1(BaseModel):
    xyz: commonValidator




#### Literal 
from typing import Literal

class QuestionCategory(BaseModel):
    category: Literal['coding', 'google_search', 'weather'] = Field()