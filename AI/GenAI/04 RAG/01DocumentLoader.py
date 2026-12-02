from langchain_community.document_loaders import TextLoader




##### Text Loader 

loader = TextLoader("path/abc.txt") # it will give object  --> it is not loaded yet

texts = loader.load() # now it is loaded in this var

print(text) # it will give a list of Object (document)
print(len(text)) # it will give the len of list means number of docs.
# Langchain treats each document as a list of cocument. thats why it is list. So, if pdf is long it can use different locations for them.
# this document will have "file source path" and "page Content".

oneDoc = texts[0]
print(oneDoc.page_content)




################## PDF Loader
from langchain_community.document_loaders import PyPDFLoader

loader = PyPDFLoader("path/abc.pdf")
docs = loader.load()
print(len(docs)) # generally number of pages in pdf is no of docs.

oneDoc = docs[0] # only opening first page
print(oneDoc.page_contet)





####### CSV Loader
from langchain_community.document_loaders import CSVLoader
loader = CSVLoader("path/abc.csv")
docs = loader.load()
print(len(docs)) # each recod is considered as a different doc.
print(docs[:5]) # print first 5 records --> it will have row entry as well



########### Web Page Loader
from langchain_community.document_loaders import WebBaseLoader
# it needs "langchain_community" and "beautifulsoup4" so install.

loader = WebBaseLoader(web_path="provide a url")
docs = loader.load()
print(docs[0].metadata)
print(docs[0].page_content)




############ Wikipedia Loader
from langchain_community.document_loaders import WikipediaLoader
# install 'wikipedia'
loader = WikipediaLoader(query="Gen AI") # it will be like searching wikipedia with query. But will look for all data related to this topic
loader = WikipediaLoader(query="Gen AI", load_max_docs=2) # here get top 2 docs.
docs = loader.load()

print(docs[0].page_content)