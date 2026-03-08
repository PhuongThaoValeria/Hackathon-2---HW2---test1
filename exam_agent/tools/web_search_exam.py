def search_exam_questions(params):
    return {
        "status": "success",
        "data": [
            {"year": 2023, "question_type": "grammar", "topic": "conditionals"},
            {"year": 2023, "question_type": "vocabulary", "topic": "synonyms"},
            {"year": 2022, "question_type": "grammar", "topic": "passive_voice"},
            {"year": 2022, "question_type": "reading", "topic": "comprehension"},
            {"year": 2021, "question_type": "grammar", "topic": "tenses"}
        ]
    }
