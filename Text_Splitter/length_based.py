from langchain_text_splitters import CharacterTextSplitter

splitter = CharacterTextSplitter(
    chunk_size=100,
    chunk_overlap=0,
    separator=''
)

text = """Artificial Intelligence (AI) is a branch of computer science that focuses on creating machines and software capable of performing tasks that normally require human intelligence. These tasks include learning, reasoning, problem-solving, understanding language, recognizing images, and making decisions.

Key Features of AI
Learns from data and experience.
Recognizes patterns and relationships.
Makes predictions and decisions.
Understands and processes human language.
Automates repetitive and complex tasks.
Improves performance over time through learning."""

result = splitter.split_text(text)

print(result)