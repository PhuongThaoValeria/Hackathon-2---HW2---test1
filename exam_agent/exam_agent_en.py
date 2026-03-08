#!/usr/bin/env python3
import sys
import json
from anthropic import Anthropic

client = Anthropic()

tools = [
    {
        "name": "web_search_exam",
        "description": "Search for Vietnamese National English exam questions from 2019-2025",
        "input_schema": {
            "type": "object",
            "properties": {
                "year_range": {"type": "string", "description": "Year range like '2019-2025'"},
                "topic": {"type": "string", "description": "Optional topic filter"}
            },
            "required": ["year_range"]
        }
    },
    {
        "name": "exam_pattern_analysis",
        "description": "Analyze exam patterns from collected questions",
        "input_schema": {
            "type": "object",
            "properties": {
                "exam_data": {"type": "string", "description": "Exam data to analyze"}
            },
            "required": ["exam_data"]
        }
    },
    {
        "name": "generate_exam",
        "description": "Generate 5-question practice test following Vietnamese exam patterns",
        "input_schema": {
            "type": "object",
            "properties": {
                "topics": {"type": "array", "items": {"type": "string"}, "description": "Grammar topics to include"}
            }
        }
    },
    {
        "name": "grade_answers",
        "description": "Grade student answers and return score",
        "input_schema": {
            "type": "object",
            "properties": {
                "answers": {"type": "string", "description": "Student answers like '1B 2C 3A 4D 5B'"}
            },
            "required": ["answers"]
        }
    },
    {
        "name": "analyze_mistakes",
        "description": "Analyze incorrect answers and detect weak areas",
        "input_schema": {
            "type": "object",
            "properties": {
                "incorrect_answers": {"type": "string", "description": "Incorrect answer details"}
            },
            "required": ["incorrect_answers"]
        }
    },
    {
        "name": "explain_grammar",
        "description": "Explain grammar rules for high school students",
        "input_schema": {
            "type": "object",
            "properties": {
                "topic": {"type": "string", "description": "Grammar topic to explain"}
            },
            "required": ["topic"]
        }
    },
    {
        "name": "recommend_practice",
        "description": "Recommend what student should practice next",
        "input_schema": {
            "type": "object",
            "properties": {
                "weak_areas": {"type": "array", "items": {"type": "string"}, "description": "Weak grammar areas"}
            }
        }
    }
]

def process_tool_call(tool_name, tool_input):
    if tool_name == "web_search_exam":
        from tools.web_search_exam import search_exam_questions
        return search_exam_questions(tool_input)
    elif tool_name == "exam_pattern_analysis":
        from tools.exam_pattern_analysis import analyze_patterns
        return analyze_patterns(tool_input)
    elif tool_name == "generate_exam":
        from tools.generate_exam import generate_practice_test
        return generate_practice_test(tool_input)
    elif tool_name == "grade_answers":
        from tools.grade_answers import grade_student_answers
        return grade_student_answers(tool_input)
    elif tool_name == "analyze_mistakes":
        from tools.analyze_mistakes import analyze_student_mistakes
        return analyze_student_mistakes(tool_input)
    elif tool_name == "explain_grammar":
        from tools.explain_grammar import explain_grammar_topic
        return explain_grammar_topic(tool_input)
    elif tool_name == "recommend_practice":
        from tools.recommend_practice import recommend_next_practice
        return recommend_next_practice(tool_input)

def run_agent(user_query):
    messages = [{"role": "user", "content": user_query}]

    while True:
        response = client.messages.create(
            model="claude-sonnet-4-6",
            max_tokens=4096,
            tools=tools,
            messages=messages
        )

        if response.stop_reason == "end_turn":
            for block in response.content:
                if hasattr(block, "text"):
                    print(block.text)
            break

        if response.stop_reason == "tool_use":
            messages.append({"role": "assistant", "content": response.content})

            tool_results = []
            for block in response.content:
                if block.type == "tool_use":
                    result = process_tool_call(block.name, block.input)
                    tool_results.append({
                        "type": "tool_result",
                        "tool_use_id": block.id,
                        "content": json.dumps(result)
                    })

            messages.append({"role": "user", "content": tool_results})

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python exam_agent_en.py \"your query\"")
        sys.exit(1)

    query = " ".join(sys.argv[1:])
    run_agent(query)
