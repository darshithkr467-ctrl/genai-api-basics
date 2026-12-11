"""Embeddings: rank sentences by how close their meaning is to a query."""
import math

from google import genai

client = genai.Client()


def embed(text: str) -> list[float]:
    result = client.models.embed_content(model="gemini-embedding-2", contents=text)
    return result.embeddings[0].values


def cosine(a: list[float], b: list[float]) -> float:
    dot = sum(x * y for x, y in zip(a, b))
    return dot / (math.hypot(*a) * math.hypot(*b))


query = "cheap flights"
sentences = ["low-cost airfare", "chicken curry recipe", "budget hotel deals"]

query_vector = embed(query)
scores = [(cosine(query_vector, embed(s)), s) for s in sentences]

print(f"Query: {query}")
for score, sentence in sorted(scores, reverse=True):
    print(f"{score:.3f}  {sentence}")
