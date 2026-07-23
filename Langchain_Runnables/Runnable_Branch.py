from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
from langchain_core.runnables import RunnableSequence, RunnablePassthrough, RunnableParallel, RunnableLambda,RunnableBranch
from langchain_groq import ChatGroq


# Runnable Branch is used to apply forward Runnables on the basis of given CONDITIONS:

load_dotenv()

def word_count(text):
    return len(text.split())

prompt1 = PromptTemplate(
    template= "Write a Report about: {topic}",
    input_variables= ['topic'] 
)

prompt2 = PromptTemplate(
    template= "Summarise the given report: {report}",
    input_variables= ['report'] 
)

model = ChatGroq( model="llama-3.3-70b-versatile")

parser = StrOutputParser()

report_gen = RunnableSequence(prompt1,model,parser)

branch_chain = RunnableBranch(
    (lambda x: len(x.split())>200, RunnableSequence(prompt2,model,parser)),
    RunnablePassthrough()
)

final_chain = RunnableSequence(report_gen,branch_chain)

print(final_chain.invoke({"topic":"Russia vs Ukraine"}))