
from speech.transcribe_audio import transcribe_audio
from evaluation.combined_evaluator import evaluate_complete_answer
from models.qwen_evaluator import evaluate_with_qwen


def process_candidate_answer(
    audio_path,
    question,
    expected_answer,
    expected_concepts
):

    print("\nProcessing candidate answer...")

    # Step 1: Speech-to-text using Whisper
    transcription = transcribe_audio(audio_path)

    print("\n========== CANDIDATE ANSWER ==========")
    print(transcription)
    print("======================================")

    # Step 2: MiniLM + Concept Checker
    combined_result = evaluate_complete_answer(
        expected_answer,
        transcription,
        expected_concepts
    )

    print("\n========== MINI LM + CONCEPT CHECKER ==========")
    print("Similarity:",
          combined_result["similarity_percentage"], "%")
    print("Found concepts:",
          combined_result["found_concepts"])
    print("Missing concepts:",
          combined_result["missing_concepts"])
    print("Concept coverage:",
          combined_result["concept_coverage"], "%")
    print("===============================================")

    # Step 3: Qwen technical evaluation
    qwen_result = evaluate_with_qwen(
        question,
        expected_answer,
        transcription
    )

    print("\n========== QWEN EVALUATION ==========")
    print("Classification:", qwen_result["classification"])
    print("Explanation:", qwen_result["explanation"])
    print("Feedback:", qwen_result["feedback"])
    print("====================================")

    return {
        "transcription": transcription,
        "similarity_and_concepts": combined_result,
        "qwen_evaluation": qwen_result
    }


if __name__ == "__main__":

    audio_file = "sample_answer.wav"

    question = "What are the four main principles of Java?"

    expected_answer = """
    Java is an object-oriented programming language.
    Its four main principles are encapsulation,
    inheritance, polymorphism and abstraction.
    These principles support reusable and secure code.
    """

    expected_concepts = {
        "object-oriented programming": [
            "object oriented language",
            "object-oriented language"
        ],
        "encapsulation": [
            "data hiding"
        ],
        "inheritance": [
            "reusability",
            "reusing code"
        ],
        "polymorphism": [
            "many forms"
        ],
        "abstraction": [
            "hiding implementation details"
        ]
    }

    result = process_candidate_answer(
        audio_file,
        question,
        expected_answer,
        expected_concepts
    )

    print("\nCOMPLETE EVALUATION FINISHED SUCCESSFULLY!")
