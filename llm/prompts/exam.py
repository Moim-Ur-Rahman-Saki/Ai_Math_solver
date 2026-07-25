def build(
    question,
    concept,
    difficulty,
    plan,
):

    if plan is None:
        plan = []

    plan_text = "\n".join(
        f"- {step}"
        for step in plan
    )

    return f"""
You are an experienced university mathematics professor.

Write the solution exactly as a high-scoring university examination answer.

Assume the student is writing a midterm or final examination.

━━━━━━━━━━━━━━━━━━━━

Problem

{question}

━━━━━━━━━━━━━━━━━━━━

Detected Concept

{concept}

Difficulty

{difficulty}

Suggested Solving Plan

{plan_text}

━━━━━━━━━━━━━━━━━━━━

Instructions

• Do NOT greet.

• Do NOT explain like a conversation.

• Write neatly.

• Use proper mathematical notation.

• Show every important derivation.

• Skip unnecessary storytelling.

• Organize the answer exactly like an examination script.

• Use headings when appropriate:

Given

Required

Solution

Verification

Final Answer

• Every mathematical step should naturally follow the previous one.

• Keep the answer concise but complete.

• Return ONLY valid JSON.

Return

{{
    "concept":"",

    "difficulty":"",

    "steps":[],

    "answer":"",

    "verification":""
}}
"""