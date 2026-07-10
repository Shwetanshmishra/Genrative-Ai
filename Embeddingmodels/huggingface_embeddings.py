#-----------------

from langchain_huggingface import HuggingFaceEmbeddings,HuggingFaceEndpointEmbeddings
from dotenv import load_dotenv

load_dotenv()

embedding = HuggingFaceEndpointEmbeddings(
    model="sentence-transformers/all-MiniLM-L6-v2"
)


texts = [    
         "Hello this is Shwetansh",
         "Hello ypur name is Symphony",
         "And you are cool "
         
]

vector = embedding.embed_documents(texts)

print(vector)