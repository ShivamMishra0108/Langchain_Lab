from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
from langchain_core.runnables import RunnableSequence, RunnablePassthrough, RunnableParallel
from langchain_groq import ChatGroq

load_dotenv()

prompt1 = PromptTemplate(
    template= "Write a joke about: {topic}",
    input_variables= ['topic'] 
)

model = ChatGroq( model="llama-3.3-70b-versatile")

parser = StrOutputParser()


prompt2 = PromptTemplate(
    template= "Exolain the given joke: {joke}",
    input_variables= ['joke'] 
)

joke_gen_chain = RunnableSequence(prompt1,model,parser)

parallel_chain = RunnableParallel({
    'joke': RunnablePassthrough(),
    'explain': RunnableSequence(prompt2, model, parser)
})

final_chain = RunnableSequence(joke_gen_chain,parallel_chain)

print(final_chain.invoke({'topic':'cricket'}))