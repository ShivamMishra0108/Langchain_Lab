from langchain_community.document_loaders import WebBaseLoader

url = "https://www.udemy.com/course/flutter-nodejs-express-mongodb-build-multi-store-app/learn/lecture/46487269#overview"

loader = WebBaseLoader(url)

docs = loader.load()

print(docs[0].page_content)