
from adaptive_engine.decision_engine import AdaptiveDecisionEngine

from adaptive_engine.followup_generator import (
    generate_adaptive_followup
)


class AdaptiveInterviewController:

    def __init__(self, max_followups=2, minimum_coverage=80):

        self.decision_engine = AdaptiveDecisionEngine(
            max_followups=max_followups,
            minimum_coverage=minimum_coverage
        )

    def process_answer(
        self,
        question,
        expected_answer,
        candidate_answer,
        qwen_result,
        combined_result,
        followup_count=0
    ):

        decision_result = self.decision_engine.decide_next_action(
            qwen_result,
            combined_result,
            followup_count
        )

        decision = decision_result["decision"]

        result = {
            "decision": decision,
            "reason": decision_result["reason"],
            "focus_concepts": decision_result["focus_concepts"],
            "followup_question": None
        }

        if decision in ["ASK_FOLLOW_UP", "ASK_PROBING_QUESTION"]:

            followup_question = generate_adaptive_followup(
                question=question,
                expected_answer=expected_answer,
                candidate_answer=candidate_answer,
                focus_concepts=decision_result["focus_concepts"],
                reason=decision_result["reason"]
            )

            result["followup_question"] = followup_question

        return result
