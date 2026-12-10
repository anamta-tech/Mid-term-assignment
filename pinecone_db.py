
import os
from dotenv import load_dotenv
from pinecone import Pinecone, ServerlessSpec

# Load API key
load_dotenv()
PINECONE_API_KEY = os.getenv("PINECONE_API_KEY")

# Connect to Pinecone
pc = Pinecone(api_key=PINECONE_API_KEY)

# Index settings
INDEX_NAME = "smart-pdf-assistant"

def create_index():
    existing_indexes = pc.list_indexes().names()

    if INDEX_NAME not in existing_indexes:
        pc.create_index(
            name=INDEX_NAME,
            dimension=384,
            metric="cosine",
            spec=ServerlessSpec(
                cloud="aws",
                region="us-east-1"
            )
        )

    return pc.Index(INDEX_NAME)


def upload_embeddings(chunks, embeddings):
    index = create_index()

    vectors = []

    for i, (chunk, embedding) in enumerate(zip(chunks, embeddings)):
        vectors.append({
            "id": str(i),
            "values": embedding.tolist(),
            "metadata": {
                "text": chunk
            }
        })

    index.upsert(vectors=vectors)

    print("Embeddings uploaded successfully!")



def search_similar_chunks(query_embedding):
    index = create_index()

    results = index.query(
        vector=query_embedding.tolist(),
        top_k=3,
        include_metadata=True
    )

    relevant_chunks = []

    for match in results["matches"]:
        relevant_chunks.append(match["metadata"]["text"])

    return relevant_chunks

