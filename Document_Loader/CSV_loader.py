from langchain_community.document_loaders import CSVLoader

loader = CSVLoader('Document_Loader/batsman_runs_ipl.csv')

docs = loader.load()

print(docs[0])
print(docs[1])