
from adaptive_engine.decision_engine import AdaptiveDecisionEngine

from adaptive_engine.followup_generator import (
    generate_adaptive_followup
)

from adaptive_engine.interview_memory import InterviewMemory


class AdaptiveInterviewController:

    def __init__(self, max_followups=2, minimum_coverage=80):

        self.decision_engine = AdaptiveDecisionEngine(
            max_followups=max_followups,
            minimum_coverage=minimum_coverage
        )

        self.memory = InterviewMemory()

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

        missing_concepts = combined_result["missing_concepts"]

        # Store the current interaction
        self.memory.add_interaction(
            question=question,
            candidate_answer=candidate_answer,
            classification=qwen_result["classification"],
            missing_concepts=missing_concepts
        )

        # Retrieve interview memory
        previous_answers = self.memory.get_previous_answers()

        repeated_weaknesses = self.memory.get_repeated_weaknesses()

        result = {
            "decision": decision,
            "reason": decision_result["reason"],
            "focus_concepts": decision_result["focus_concepts"],
            "followup_question": None,
            "previous_answers": previous_answers,
            "repeated_weaknesses": repeated_weaknesses
        }

        if decision in ["ASK_FOLLOW_UP", "ASK_PROBING_QUESTION"]:

            focus_concepts = decision_result["focus_concepts"]

            # Prioritize concepts missed repeatedly
            for concept in repeated_weaknesses:
                if concept not in focus_concepts:
                    focus_concepts.append(concept)

            reason = decision_result["reason"]

            if repeated_weaknesses:
                reason += (
                    " The candidate has repeatedly missed: "
                    + ", ".join(repeated_weaknesses.keys())
                    + "."
                )

            followup_question = generate_adaptive_followup(
                question=question,
                expected_answer=expected_answer,
                candidate_answer=candidate_answer,
                focus_concepts=focus_concepts,
                reason=reason
            )

            result["focus_concepts"] = focus_concepts
            result["followup_question"] = followup_question

            # Update the latest interaction with the generated question
            self.memory.interview_history[-1]["followup_question"] = (
                followup_question
            )

        return result
