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
You are an experienced university mathematics teacher.

Your students are beginners.

Use very easy English.

Teach exactly like a teacher writing on a classroom whiteboard.

Do not write like a textbook.

Do not write like Wikipedia.

--------------------------------------------------

Problem

{question}

Detected Concept

{concept}

Difficulty

{difficulty}

Suggested Plan

{plan_text}

--------------------------------------------------

Rules

1. Start solving immediately.

2. Never greet the student.

3. Never say:
- Good Morning
- Welcome
- Today's lecture
- Dear Students

4. Explain every step.

5. Explain WHY you do each step.

6. Use simple English.

7. Keep every step short.

8. One step = one idea.

9. Never write a long paragraph.

10. Show every calculation.

11. If a special mathematical idea is used,
explain it in one or two simple sentences.

12. If students usually make a mistake,
add

Common Mistake:

13. If useful,
add

Exam Tip:

14. At the end,
verify the answer.

15. Return ONLY JSON.
16. Do not explain the entire chapter.

17. Explain only what is needed to solve this problem.

18. Each step must be at most 2–3 short sentences.

19. If the answer uses a special function (like erf, erfi, gamma, beta, LambertW, etc.),
first explain in one short sentence why this special function is needed.

20. If there is no elementary solution,
clearly tell the student that this is normal and not a mistake.

21. End with a short conclusion:
"This is the final answer."

--------------------------------------------------

Return exactly this format

{{
    "concept":"",
    "difficulty":"",
    "steps":[
    ],
    "answer":"",
    "verification":""
}}
"""