from docx import Document
from sentence_transformers import SentenceTransformer
import faiss
import numpy as np
import ollama

# Load DOCX
doc = Document(r"C:\Users\adity\OneDrive\Desktop\RAG_Sanskrit_Tushar\data\Rag-docs.docx")

text = ""

for para in doc.paragraphs:
    text += para.text + "\n"

# Split into chunks
chunks = text.split("\n")

chunks = [chunk for chunk in chunks if len(chunk.strip()) > 20]

# Load embedding model
model = SentenceTransformer("paraphrase-multilingual-MiniLM-L12-v2")

# Create embeddings
embeddings = model.encode(chunks)

# Create FAISS index
dimension = embeddings.shape[1]

index = faiss.IndexFlatL2(dimension)

index.add(np.array(embeddings))

print("Sanskrit RAG System Ready!")

while True:
    query = input("\nAsk Question: ")

    if query.lower() == "exit":
        break

    # Query embedding
    query_embedding = model.encode([query])

    # Search
    distances, indices = index.search(np.array(query_embedding), k=3)

    retrieved_text = ""

    for idx in indices[0]:
        retrieved_text += chunks[idx] + "\n"

    prompt = f"""
Answer the question using the context below.

Context:
{retrieved_text}

Question:
{query}

Answer:
"""

    response = ollama.chat(
        model='tinyllama',
        messages=[
            {'role': 'user', 'content': prompt}
        ]
    )

    print("\nAnswer:")
    print(response['message']['content'])