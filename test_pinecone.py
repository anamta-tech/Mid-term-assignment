
from embeddings import create_embeddings
from pinecone_db import upload_embeddings

# Test chunks
chunks = [
    "The lion was sleeping in the forest.",
    "The mouse helped the lion."
]

# Create embeddings
embeddings = create_embeddings(chunks)

# Upload to Pinecone
upload_embeddings(chunks, embeddings)
