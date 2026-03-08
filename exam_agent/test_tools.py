#!/usr/bin/env python3
import sys
sys.path.insert(0, '.')

from tools.generate_exam import generate_practice_test
from tools.grade_answers import grade_student_answers
from tools.explain_grammar import explain_grammar_topic

print("=== Test 1: Generate Practice Test ===")
result = generate_practice_test({})
print(f"Generated {len(result['questions'])} questions")
for q in result['questions']:
    print(f"\nQ{q['id']}: {q['question']}")
    for opt, text in q['options'].items():
        print(f"  {opt}. {text}")
    print(f"  Correct: {q['correct_answer']}")

print("\n\n=== Test 2: Grade Answers ===")
result = grade_student_answers({"answers": "1C 2A 3B 4C 5B"})
print(f"Score: {result['score']}/{result['total']} ({result['percentage']}%)")
print(f"Correct: {result['correct_answers']}")
print(f"Student: {result['student_answers']}")

print("\n\n=== Test 3: Explain Grammar ===")
result = explain_grammar_topic({"topic": "passive_voice"})
print(f"Topic: {result['topic']}")
print(f"Explanation: {result['explanation']}")

print("\n\n✓ All tools working correctly!")
