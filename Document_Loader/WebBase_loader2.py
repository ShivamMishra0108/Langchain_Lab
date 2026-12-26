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

url = "https://www.amazon.in/iPhone-Air-TB-Thinnest-Promotion/dp/B0FQG1TPG9/ref=sr_1_1_sspa?adgrpid=1318316048543733&dib=eyJ2IjoiMSJ9.7-NBKkMDm8rP9LOj7-EVObRhvkzWSLyt6HspiXuz5oj72ah0VsTiQIgLpBGpk9UD-kZOPUljod3RNRp_hT5TS5eByB4lJ3i5WPvZcHNvSi7QfNKsSDZcV5LO40SsOEZoqkJNbtjRG3K7dLUqa2TRm2rdMKjtn9DRqz10trOZWwRqNiI7J76Obmg7bCWymjGZj6frppfotu-u5zHxvCqinLkz717MI8FYV_y8IGvFDJc.L3ImY4E4NubogGvwwFqJFmGxyuwR3PtYGrvHHEVrUAQ&dib_tag=se&hvadid=82395024197633&hvbmt=be&hvdev=c&hvlocphy=154824&hvnetw=o&hvqmt=e&hvtargid=kwd-82395633013461%3Aloc-90&hydadcr=26420_2800889&keywords=iphone+17&mcid=76509feddebf3c6ab89310dc7410c89a&msclkid=83a1abdf248118f119c4c1bc5c157752&qid=1784903834&sr=8-1-spons&aref=rSM0kVIOtr&sp_csd=d2lkZ2V0TmFtZT1zcF9hdGY&psc=1"

loader = WebBaseLoader(url)

docs = loader.load()

chain = prompt | model | parser

print(chain.invoke({'question':'What is the price and name of the product','page':docs[0].page_content}))