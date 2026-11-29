
def check_concepts(candidate_answer, expected_concepts):

    answer = candidate_answer.lower()

    found_concepts = []
    missing_concepts = []

    for concept, alternatives in expected_concepts.items():

        phrases = [concept.lower()] + [
            phrase.lower() for phrase in alternatives
        ]

        if any(phrase in answer for phrase in phrases):
            found_concepts.append(concept)
        else:
            missing_concepts.append(concept)

    total = len(expected_concepts)

    coverage = (
        len(found_concepts) / total * 100
        if total > 0 else 0
    )

    return {
        "found_concepts": found_concepts,
        "missing_concepts": missing_concepts,
        "concept_coverage": round(coverage, 2)
    }
