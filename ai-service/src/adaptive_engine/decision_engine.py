
class AdaptiveDecisionEngine:

    def __init__(self, max_followups=2, minimum_coverage=80):

        self.max_followups = max_followups
        self.minimum_coverage = minimum_coverage

    def decide_next_action(
        self,
        qwen_result,
        combined_result,
        followup_count=0
    ):

        classification = qwen_result["classification"].lower()

        coverage = combined_result["concept_coverage"]

        missing_concepts = combined_result["missing_concepts"]

        # Rule 1: Follow-up limit reached
        if followup_count >= self.max_followups:

            return {
                "decision": "MOVE_TO_NEXT_QUESTION",
                "reason": "Maximum follow-up limit reached.",
                "focus_concepts": []
            }

        # Rule 2: Incorrect answer
        if classification == "incorrect":

            return {
                "decision": "ASK_PROBING_QUESTION",
                "reason": "The candidate's answer is incorrect.",
                "focus_concepts": missing_concepts
            }

        # Rule 3: Partially correct answer
        if classification == "partially correct":

            return {
                "decision": "ASK_FOLLOW_UP",
                "reason": "The answer is partially correct.",
                "focus_concepts": missing_concepts
            }

        # Rule 4: Correct classification but insufficient coverage
        if coverage < self.minimum_coverage or missing_concepts:

            return {
                "decision": "ASK_FOLLOW_UP",
                "reason": "Some expected concepts are missing.",
                "focus_concepts": missing_concepts
            }

        # Rule 5: Good answer
        return {
            "decision": "MOVE_TO_NEXT_QUESTION",
            "reason": "The candidate provided a satisfactory answer.",
            "focus_concepts": []
        }
