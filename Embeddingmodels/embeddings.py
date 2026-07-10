from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv

load_dotenv()
embeddings= OpenAIEmbeddings(
    model="text-embedding-3-large",
    dimensions=64
    )

#vector = embeddings.embed_query("you are going to learn Gen AI")

texts = [    
         "Hello this is Shwetansh",
         "Hello ypur name is Symphony",
         "And you are cool "
         
]

vector = embeddings.embed_documents(texts)

print(vector)