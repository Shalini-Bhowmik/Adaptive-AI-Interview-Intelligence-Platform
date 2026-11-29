from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity


# Load MiniLM model
print("Loading MiniLM model...")

model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2"
)

print("MiniLM model loaded successfully!")


def evaluate_answer(expected_answer, candidate_answer):

    # Convert both answers into embeddings
    embeddings = model.encode([
        expected_answer,
        candidate_answer
    ])

    # Calculate cosine similarity
    similarity = cosine_similarity(
        [embeddings[0]],
        [embeddings[1]]
    )[0][0]

    # Convert score into percentage
    similarity_percentage = round(
        float(similarity) * 100, 2
    )

    # Return evaluation result
    return {
        "similarity_score": round(float(similarity), 4),
        "similarity_percentage": similarity_percentage
    }


# Test the reusable function
if __name__ == "__main__":

    expected = """
    Encapsulation is the process of wrapping data
    and methods into a single unit and restricting
    direct access to data using access modifiers.
    """

    candidate = """
    Encapsulation means combining variables and
    methods inside a class and protecting data
    using access modifiers.
    """

    result = evaluate_answer(expected, candidate)

    print("\n========== EVALUATION RESULT ==========")
    print("Similarity Score:", result["similarity_score"])
    print("Similarity Percentage:",
          result["similarity_percentage"], "%")
    print("======================================")