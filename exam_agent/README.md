# AI Exam Practice Agent

An AI-powered English tutor for Vietnamese high school students preparing for the National High School Graduation Exam (THPT).

## Features

- AI agent orchestration with tool calling
- Web search for exam questions (2019-2025)
- Exam pattern analysis
- Practice test generation
- Answer grading
- Mistake analysis
- Grammar explanations
- Practice recommendations

## Installation

```bash
pip install anthropic
```

Set your API key:

```bash
export ANTHROPIC_API_KEY='your-api-key'
```

## Usage

```bash
python exam_agent_en.py "your query"
```

## Basic Queries (Single Tool)

```bash
# T1 - Generate exam
python exam_agent_en.py "Generate today's English exam practice"

# T2 - Grade answers
python exam_agent_en.py "Grade my answers: 1B 2C 3A 4D 5B"

# T3 - Grammar explanation
python exam_agent_en.py "Explain passive voice"

# T4 - Analyze mistakes
python exam_agent_en.py "Analyze my mistakes from last test"

# T5 - Recommend practice
python exam_agent_en.py "What should I practice next?"
```

## Advanced Queries (Multi-Step Reasoning)

```bash
# Full workflow
python exam_agent_en.py "Search exam patterns from 2019-2025, analyze them, and generate a practice test"

# Generate and grade
python exam_agent_en.py "Generate a test and grade these answers: 1C 2A 3B 4C 5B"

# Analyze and recommend
python exam_agent_en.py "Analyze my weak areas in conditionals and recommend practice"
```

## Project Structure

```
exam_agent/
├── exam_agent_en.py
├── tools/
│   ├── web_search_exam.py
│   ├── exam_pattern_analysis.py
│   ├── generate_exam.py
│   ├── grade_answers.py
│   ├── analyze_mistakes.py
│   ├── explain_grammar.py
│   └── recommend_practice.py
├── data/
│   └── exam_patterns.json
└── README.md
```

## Tools

### 1. web_search_exam
Search for Vietnamese National English exam questions from 2019-2025.

### 2. exam_pattern_analysis
Analyze collected questions and extract patterns.

### 3. generate_exam
Generate 5-question practice test following Vietnamese exam patterns.

### 4. grade_answers
Grade student answers and return score.

### 5. analyze_mistakes
Analyze incorrect answers and detect weak areas.

### 6. explain_grammar
Explain grammar rules for high school students.

### 7. recommend_practice
Recommend what student should practice next.

## Example Output

```
Question 1:
If she _____ harder, she would have passed the exam.
A. studied
B. studies
C. had studied
D. studying

Answer: C
```

## License

MIT
