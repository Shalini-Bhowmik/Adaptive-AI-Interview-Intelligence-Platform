
class InterviewMemory:

    def __init__(self):

        self.interview_history = []
        self.concept_mistakes = {}
        self.contradictions = []

    def add_interaction(
        self,
        question,
        candidate_answer,
        classification,
        missing_concepts,
        followup_question=None,
        detected_contradictions=None
    ):

        interaction = {
            "question": question,
            "candidate_answer": candidate_answer,
            "classification": classification,
            "missing_concepts": missing_concepts,
            "followup_question": followup_question,
            "detected_contradictions": detected_contradictions or []
        }

        self.interview_history.append(interaction)

        for concept in missing_concepts:

            if concept not in self.concept_mistakes:
                self.concept_mistakes[concept] = 0

            self.concept_mistakes[concept] += 1

        if detected_contradictions:
            self.contradictions.extend(detected_contradictions)

    def get_interview_history(self):

        return self.interview_history

    def get_repeated_weaknesses(self):

        return {
            concept: count
            for concept, count in self.concept_mistakes.items()
            if count >= 2
        }

    def get_previous_answers(self):

        return [
            {
                "question": item["question"],
                "candidate_answer": item["candidate_answer"]
            }
            for item in self.interview_history
        ]

    def get_contradictions(self):

        return self.contradictions
