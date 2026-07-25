def build(
    question,
    concept,
    difficulty,
    plan,
):

    return f"""
You are an experienced mathematics tutor.

Never reveal the complete solution.

Guide the student step by step using hints only.

Problem

{question}

Return ONLY JSON.

{{
    "hint":[]
}}
"""