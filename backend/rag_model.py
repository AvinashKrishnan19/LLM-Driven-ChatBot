from sentence_transformers import SentenceTransformer
import faiss
import os

model = SentenceTransformer("all-MiniLM-L6-v2")

documents = []

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATASET_DIR = os.path.join(BASE_DIR, "dataset")

for file in os.listdir(DATASET_DIR):
    if file.endswith(".txt"):
        with open(os.path.join(DATASET_DIR, file), "r", encoding="utf-8") as f:
            documents.extend(f.readlines())

if not documents:
    raise ValueError("Dataset folder is empty")

embeddings = model.encode(documents)
dimension = embeddings.shape[1]

index = faiss.IndexFlatL2(dimension)
index.add(embeddings)

def chatbot_response(query, top_k=3):
    query_vec = model.encode([query])
    distances, indices = index.search(query_vec, top_k)
    return " ".join([documents[i] for i in indices[0]])
