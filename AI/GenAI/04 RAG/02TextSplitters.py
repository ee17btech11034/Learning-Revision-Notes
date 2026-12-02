from langchain_text_splitters import RecursiveCharacterTextSplitter

text = "Hi, My name is Raja Asiwal and I am a SDE."

splitter = RecursiveCharacterTextSplitter(chunk_size=100, chunk_overlap=0)
# chunk_size --> size we will be taking for one chunk --> Here 100 means 100 characters
# chunk_overlap --> sometimes a word is half in previous and next chunk, this may lead to less meaning to the data. So we say overlap these many character. --> zero means do not want to overlap


chunks = splitter.split_text(text)






#### Document text loader
splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)

text_chunks = splitter.split_documents(docs) # docs is from text loader
# len(text_chunks) # this will be list of docs


pdf_chunks = splitter.split_documents(docs) # docs is from pypdf loader
# len(pdf_chunks) # 