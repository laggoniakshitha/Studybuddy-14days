import numpy as np
from fastembed import TextEmbedding

sentences = [
    "AI helps computers learn from data.",
    "Machine learning models improve with more examples.",
    "Neural networks are used in deep learning.",
    "I cooked rice and dal for lunch.",
    "India won the cricket match yesterday.",
    "It is raining heavily in Hyderabad today.",
]

model = TextEmbedding(model_name="BAAI/bge-small-en-v1.5")

vectors = np.array(list(model.embed(sentences)))

print("Vector shape:", vectors.shape)
print("First 5 numbers:", vectors[0][:5])

def cosine(a, b):
    return float(np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b)))

print("\nCosine similarity with sentence 1:")
for i in range(1, len(sentences)):
    score = cosine(vectors[0], vectors[i])
    print(round(score, 3), "-", sentences[i])