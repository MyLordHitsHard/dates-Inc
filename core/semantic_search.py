import faiss
import numpy as np
from openai import OpenAI

client = OpenAI()

dim = 1536
index = faiss.IndexFlatL2(dim)

memory = []

def add_event_vector(text):

    emb = client.embeddings.create(
        model="text-embedding-3-small",
        input=text
    )

    vec = np.array([emb.data[0].embedding]).astype("float32")

    index.add(vec)
    memory.append(text)

def semantic_query(q):

    emb = client.embeddings.create(
        model="text-embedding-3-small",
        input=q
    )

    vec = np.array([emb.data[0].embedding]).astype("float32")

    D,I = index.search(vec,5)

    return [memory[i] for i in I[0]]