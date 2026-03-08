def grade_student_answers(params):
    correct = ["C", "A", "B", "C", "B"]
    answers = params.get("answers", "").replace(" ", "").upper()
    student = [answers[i+1] for i in range(0, len(answers), 2) if i+1 < len(answers)]

    score = sum(1 for i, ans in enumerate(student) if i < len(correct) and ans == correct[i])

    return {
        "score": score,
        "total": 5,
        "percentage": (score / 5) * 100,
        "correct_answers": correct,
        "student_answers": student
    }
