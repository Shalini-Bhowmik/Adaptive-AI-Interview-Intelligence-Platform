
from .semantic_evaluator import evaluate_answer
from .concept_checker import check_concepts


def evaluate_complete_answer(
    expected_answer,
    candidate_answer,
    expected_concepts
):

    # Step 1: Semantic similarity
    semantic_result = evaluate_answer(
        expected_answer,
        candidate_answer
    )

    # Step 2: Concept coverage
    concept_result = check_concepts(
        candidate_answer,
        expected_concepts
    )

    # Step 3: Combine results
    combined_result = {
        "similarity_score": semantic_result["similarity_score"],
        "similarity_percentage": semantic_result["similarity_percentage"],
        "found_concepts": concept_result["found_concepts"],
        "missing_concepts": concept_result["missing_concepts"],
        "concept_coverage": concept_result["concept_coverage"]
    }

    return combined_result
