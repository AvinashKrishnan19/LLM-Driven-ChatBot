from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import os

documents = []

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATASET_DIR = os.path.join(BASE_DIR, "dataset")

for file in os.listdir(DATASET_DIR):
    if file.endswith(".txt"):
        with open(os.path.join(DATASET_DIR, file), "r", encoding="utf-8") as f:
            documents.extend(f.readlines())

if not documents:
    raise ValueError("No .txt files found in dataset folder")

vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(documents)

def chatbot_response(user_input):
    user_vec = vectorizer.transform([user_input])
    similarity = cosine_similarity(user_vec, X)
    index = similarity.argmax()
    return documents[index]
