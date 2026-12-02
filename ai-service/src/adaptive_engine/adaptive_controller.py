
from adaptive_engine.decision_engine import AdaptiveDecisionEngine

from adaptive_engine.followup_generator import (
    generate_adaptive_followup
)

from adaptive_engine.interview_memory import InterviewMemory

from adaptive_engine.contradiction_detector import (
    ContradictionDetector
)


class AdaptiveInterviewController:

    def __init__(self, max_followups=2, minimum_coverage=80):

        self.decision_engine = AdaptiveDecisionEngine(
            max_followups=max_followups,
            minimum_coverage=minimum_coverage
        )

        self.memory = InterviewMemory()

        self.contradiction_detector = ContradictionDetector()

    def process_answer(
        self,
        question,
        expected_answer,
        candidate_answer,
        qwen_result,
        combined_result,
        followup_count=0
    ):

        # Step 1: Retrieve previous answers before storing current answer
        previous_answers = self.memory.get_previous_answers()

        # Step 2: Check for contradictions
        detected_contradictions = (
            self.contradiction_detector.check_contradiction(
                question,
                candidate_answer,
                previous_answers
            )
        )

        # Step 3: Make the normal adaptive decision
        decision_result = self.decision_engine.decide_next_action(
            qwen_result,
            combined_result,
            followup_count
        )

        decision = decision_result["decision"]

        reason = decision_result["reason"]

        focus_concepts = list(
            decision_result["focus_concepts"]
        )

        # Step 4: Override decision if a contradiction is detected
        if (
            detected_contradictions
            and followup_count < self.decision_engine.max_followups
        ):

            decision = "ASK_PROBING_QUESTION"

            reason = (
                "A contradiction was detected between the candidate's "
                "previous and current answers."
            )

            for contradiction in detected_contradictions:

                reason += (
                    " Previous statement: "
                    + contradiction["previous_answer"]
                    + " Current statement: "
                    + contradiction["current_answer"]
                )

        # Step 5: Store the current interaction and contradictions
        missing_concepts = combined_result["missing_concepts"]

        self.memory.add_interaction(
            question=question,
            candidate_answer=candidate_answer,
            classification=qwen_result["classification"],
            missing_concepts=missing_concepts,
            detected_contradictions=detected_contradictions
        )

        # Step 6: Retrieve updated interview memory
        previous_answers = self.memory.get_previous_answers()

        repeated_weaknesses = (
            self.memory.get_repeated_weaknesses()
        )

        result = {
            "decision": decision,
            "reason": reason,
            "focus_concepts": focus_concepts,
            "followup_question": None,
            "previous_answers": previous_answers,
            "repeated_weaknesses": repeated_weaknesses,
            "detected_contradictions": detected_contradictions
        }

        # Step 7: Generate a follow-up question when required
        if decision in ["ASK_FOLLOW_UP", "ASK_PROBING_QUESTION"]:

            for concept in repeated_weaknesses:

                if concept not in focus_concepts:
                    focus_concepts.append(concept)

            followup_question = generate_adaptive_followup(
                question=question,
                expected_answer=expected_answer,
                candidate_answer=candidate_answer,
                focus_concepts=focus_concepts,
                reason=reason
            )

            result["focus_concepts"] = focus_concepts

            result["followup_question"] = followup_question

            # Store generated question in interview history
            self.memory.interview_history[-1]["followup_question"] = (
                followup_question
            )

        return result
