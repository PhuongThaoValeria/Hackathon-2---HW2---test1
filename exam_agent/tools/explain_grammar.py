def explain_grammar_topic(params):
    topic = params.get("topic", "").lower()

    explanations = {
        "passive_voice": "Used when the action is more important than who does it. Form: be + past participle. Example: The book was written by her.",
        "conditionals": "Describe hypothetical situations. Type 3: If + past perfect, would have + past participle. Example: If I had studied, I would have passed.",
        "tenses": "Show when actions happen. Present simple for habits, past simple for completed actions, present perfect for experiences.",
        "prepositions": "Show relationships between words. Common: at (time/place), in (enclosed space), on (surface)."
    }

    return {
        "topic": topic,
        "explanation": explanations.get(topic, "Grammar topic explanation")
    }
