from langchain_text_splitters import Language, RecursiveCharacterTextSplitter

splitter = RecursiveCharacterTextSplitter.from_language(
    language=Language.PYTHON,
    chunk_size=200,
    chunk_overlap=0
)

code = """class Feedback(BaseModel):

    sentiment: Literal['positive', 'negative'] = Field(description="Give the sentiment of the output")

parser2 = PydanticOutputParser(pydantic_object=Feedback)

prompt1 = PromptTemplate(
    template="Generate the positive or negative sentiment of the feedback that is {feedback} \n {format_instruction}",
    input_variables=['feedback'],
    partial_variables={'format_instruction':parser2.get_format_instructions()}
)

prompt2 = PromptTemplate(
    template="Write an appropriate response to the positive feedback \n {feedback}",
    input_variables=['feedback']
)

prompt3 = PromptTemplate(
    template="Write an appropriate response to the negative feedback \n {feedback}",
    input_variables=['feedback']
)

classifier_chain = prompt1 | model | parser2

branch_Chain = RunnableBranch(
    (lambda x: x.sentiment == 'positive', prompt2 | model | parser1 ),
    (lambda x: x.sentiment == 'negative', prompt3 | model | parser1 ),
    RunnableLambda(lambda x:'could not find sentiment')
)

chain = classifier_chain | branch_Chain

print(chain.invoke({'feedback': "This is a beautiful phone" }))

chain.get_graph().print_ascii()"""

chunks = splitter.split_text(code)

print(len(chunks))
print(chunks)