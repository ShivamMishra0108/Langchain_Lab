from langchain_community.document_loaders import PyPDFLoader

loader = PyPDFLoader('Document_Loader/Profile.pdf')

docs = loader.load()

print(docs[0].page_content)
print(docs[1].metadata)