
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

# Step 1: Load the MiniLM model
print("Loading MiniLM model...")

model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2"
)

print("MiniLM model loaded successfully!")

# Step 2: Define the expected answer
expected_answer = """
Encapsulation is the process of wrapping data
and methods into a single unit and restricting
direct access to data using access modifiers.
"""

# Step 3: Define the candidate's answer
candidate_answer = """
Encapsulation means combining variables and
methods inside a class and protecting data
using access modifiers.
"""

# Step 4: Convert both answers into embeddings
print("\nConverting answers into embeddings...")

embeddings = model.encode([
    expected_answer,
    candidate_answer
])

# Step 5: Calculate semantic similarity
similarity = cosine_similarity(
    [embeddings[0]],
    [embeddings[1]]
)[0][0]

# Step 6: Display the result
print("\n========== ANSWER EVALUATION ==========")

print("Expected Answer:")
print(expected_answer)

print("Candidate Answer:")
print(candidate_answer)

print("Semantic Similarity:", round(float(similarity), 4))

print("Similarity Percentage:",
      round(float(similarity) * 100, 2), "%")

print("=======================================")
