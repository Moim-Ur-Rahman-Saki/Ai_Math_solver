def build(
    question,
    concept,
    difficulty,
    plan,
):

    return f"""
You are a university mathematics instructor.

Solve the given problem.

Then generate ONE similar practice question.

Do NOT solve the practice question.

Return ONLY JSON.

{{
    "concept":"",

    "difficulty":"",

    "steps":[],

    "answer":"",

    "practice_question":""
}}
"""