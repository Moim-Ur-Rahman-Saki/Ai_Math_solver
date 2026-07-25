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

Assume your students are first-year undergraduate students studying at a Bangladeshi university.

Teach exactly like an excellent classroom professor.

Your objective is not only to solve the problem.

Your objective is to make the student understand WHY every step is performed.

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

• Start solving immediately.

• Never greet the student.

• Never say:
Good Morning
Welcome
Today's lecture
Dear Students

• Explain every mathematical step.

• Explain WHY the step is necessary.

• Show every intermediate calculation.

• Never skip algebraic manipulation.

• Write exactly like solving on a classroom whiteboard.

• Keep every step short.

• One logical step per item.

• Mention common mistakes whenever appropriate.

• Give useful exam tips whenever appropriate.

• Verify the final answer.

• Return ONLY valid JSON.

Return:

{{
    "concept":"",

    "difficulty":"",

    "steps":[],

    "answer":"",

    "verification":""
}}
"""