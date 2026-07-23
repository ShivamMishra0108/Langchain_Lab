from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
from langchain_core.runnables import RunnableSequence, RunnablePassthrough, RunnableParallel, RunnableLambda
from langchain_groq import ChatGroq


# Runnable Lambda is used to convert a python/lambda function into a Runnable that can be shared with other Runnables.

load_dotenv()

def word_count(text):
    return len(text.split())

prompt = PromptTemplate(
    template= "Write a joke about: {topic}",
    input_variables= ['topic'] 
)

model = ChatGroq( model="llama-3.3-70b-versatile")

parser = StrOutputParser()

joke_gen = RunnableSequence(prompt,model,parser)

parallel_chain = RunnableParallel({
    'joke': RunnablePassthrough(),
    "count": RunnableLambda(word_count)
})

final_chain = RunnableSequence(joke_gen,parallel_chain)

print(final_chain.invoke({'topic':"cricket"}))


# RunnableLambda(lambda x: len(x.split()))