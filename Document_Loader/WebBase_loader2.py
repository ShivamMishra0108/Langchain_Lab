from langchain_community.document_loaders import WebBaseLoader
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv()

prompt = PromptTemplate(
    template='answer the question: {question}, \n from the page: {page}',
    input_variables=['question','page']
)

model = ChatGroq( model="llama-3.3-70b-versatile")

parser = StrOutputParser()

url = "https://www.amazon.in/s?k=iphone+17&adgrpid=1318316048543733&hvadid=82395024197633&hvbmt=be&hvdev=c&hvlocphy=154824&hvnetw=o&hvqmt=e&hvtargid=kwd-82395633013461%3Aloc-90&hydadcr=26420_2800889&mcid=76509feddebf3c6ab89310dc7410c89a&msclkid=83a1abdf248118f119c4c1bc5c157752&tag=msndeskstdin-21&ref=pd_sl_6u7afn3yim_e"

loader = WebBaseLoader(url)

docs = loader.load()

chain = prompt | model | parser

print(chain.invoke({'question':'What is the price and name of the product','page':docs[0].page_content}))