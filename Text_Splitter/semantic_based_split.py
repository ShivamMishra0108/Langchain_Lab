from langchain_experimental.text_splitter import SemanticChunker
from langchain_google_genai import GoogleGenerativeAIEmbeddings

embeddings = GoogleGenerativeAIEmbeddings(
    model="models/embedding-001"
)
from dotenv import load_dotenv

load_dotenv()

splitter = SemanticChunker(
    embeddings,
    breakpoint_threshold_type='standard_deviation',
    breakpoint_threshold_amount=1
)

sample = """Space research is the scientific study of outer space using satellites, telescopes, space probes, and spacecraft. It helps scientists understand the origin of the universe, the formation of stars and planets, and the possibility of life beyond Earth. Space agencies such as NASA, ESA, and ISRO conduct missions to explore the Moon, Mars, and other celestial bodies. These missions collect valuable data that improves our knowledge of astronomy, physics, and planetary science.

Space research also has many practical benefits for everyday life. Satellites developed through space programs enable GPS navigation, weather forecasting, disaster management, communication, and environmental monitoring. Advances made for space exploration have also led to innovations in medicine, materials science, and computer technology. As technology continues to improve, space research is expected to play a key role in future human exploration, the search for extraterrestrial life, and the development of sustainable technologies for both Earth and space.
"""

chunks = splitter.create_documents([sample])

print(len(chunks))

