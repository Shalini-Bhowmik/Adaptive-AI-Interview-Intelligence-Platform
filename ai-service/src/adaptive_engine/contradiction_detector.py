
class ContradictionDetector:

    def __init__(self):

        self.contradictions = []

    def check_contradiction(
        self,
        current_question,
        current_answer,
        previous_answers
    ):

        current_text = current_answer.lower()

        detected = []

        contradiction_pairs = [
            ("maintains insertion order", "does not maintain insertion order"),
            ("is thread safe", "is not thread safe"),
            ("allows duplicate keys", "does not allow duplicate keys"),
            ("allows null keys", "does not allow null keys"),
            ("is mutable", "is immutable"),
            ("is synchronous", "is asynchronous"),
            ("uses stack memory", "does not use stack memory")
        ]

        for previous in previous_answers:

            previous_text = previous["candidate_answer"].lower()

            for statement_a, statement_b in contradiction_pairs:

                if (
                    statement_a in previous_text
                    and statement_b in current_text
                ) or (
                    statement_b in previous_text
                    and statement_a in current_text
                ):

                    contradiction = {
                        "previous_question": previous["question"],
                        "previous_answer": previous["candidate_answer"],
                        "current_question": current_question,
                        "current_answer": current_answer,
                        "conflicting_statements": [
                            statement_a,
                            statement_b
                        ]
                    }

                    detected.append(contradiction)

        self.contradictions.extend(detected)

        return detected

    def get_contradictions(self):

        return self.contradictions
