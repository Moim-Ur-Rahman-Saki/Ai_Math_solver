from copy import deepcopy

from solver.manager import (
    parse_equations,
    solve_equations,
)

from reasoning.manager import analyze
from formatter.manager import format_solution
from step_generator.manager import generate_steps
from cache.manager import CacheManager
from verification.manager import VerificationManager
from llm.manager import LLMManager
from ocr.manager import extract_math_text

def solve_math(question=None, image_path=None):


    if image_path is not None:

        equations = extract_math_text(image_path)

        if not equations:

            return {

                "success": False,

                "problem": "",

                "concept": None,

                "difficulty": None,

                "solver": None,

                "verification": "OCR Failed",

                "steps": [],

                "answer": "No mathematical expression detected.",

                "cache_hit": False,

            }

        question = "\n".join(equations)

    else:

        if not question:

            return {

                "success": False,

                "problem": "",

                "concept": None,

                "difficulty": None,

                "solver": None,

                "verification": "No Input",

                "steps": [],

                "answer": "No input provided.",

                "cache_hit": False,

            }







    equations = [question]

    original_question = question

    # --------------------------------
    # Parse
    # --------------------------------

    parsed = parse_equations(
        equations,
    )

    if not parsed:

        return {

            "success": False,

            "problem": original_question,

            "concept": None,

            "difficulty": None,

            "solver": None,

            "verification": "Parse Failed",

            "steps": [],

            "answer": "Unable to parse expression.",

            "cache_hit": False,

        }

    teacher_parsed = deepcopy(
        parsed,
    )

    # --------------------------------
    # Reasoning
    # --------------------------------

    (
        metadata,
        features,
        concept,
        plan,
        execution,
        tree,
        score,
        difficulty,
        expression_type,
    ) = analyze(

        equations,

        parsed,

    )

    # --------------------------------
    # Managers
    # --------------------------------

    cache = CacheManager()

    verifier = VerificationManager()

    llm = LLMManager()

    # --------------------------------
    # Canonical Cache Key
    # --------------------------------

    cache_key = "\n".join(

        str(expression)

        for expression in parsed

    )

    # --------------------------------
    # Cache Search
    # --------------------------------

    cached = cache.search(

        cache_key,

    )

    if cached:

        return {

            "success": True,

            "problem": original_question,

            "concept": concept.name,

            "difficulty": cached.difficulty,

            "solver": "cache",

            "verification": "Verified",

            "steps": cached.steps,

            "answer": cached.answer,

            "cache_hit": True,

        }

    # --------------------------------
    # Native / SymPy Solver
    # --------------------------------

    result = solve_equations(

        parsed,

        concept,

    )

        # --------------------------------
    # LLM Fallback
    # --------------------------------

    if not result.get("success"):

        llm_result = llm.solve(

            question=original_question,

            concept=concept.name,

            difficulty=difficulty.level,

            plan=plan.steps,

            mode="teacher",

        )

        # --------------------------------
        # Cache ONLY LLM Answers
        # --------------------------------

        answer_text = (
            llm_result.get(
                "answer",
                "",
            )
            or ""
        ).strip().lower()

        has_real_answer = (

            answer_text != ""

            and "no solution" not in answer_text

        )

        if has_real_answer:

            cache.save(

                question=original_question,

                cache_key=cache_key,

                answer=llm_result["answer"],

                steps=llm_result["steps"],

                solver="gemini",

                difficulty=difficulty.level,

                verified=True,

            )

        return {

            "success": True,

            "problem": original_question,

            "concept": llm_result["concept"],

            "difficulty": llm_result["difficulty"],

            "solver": "gemini",

            "verification": llm_result["verification"],

            "steps": llm_result["steps"],

            "answer": llm_result["answer"],

            "cache_hit": False,

        }

    # --------------------------------
    # Verification
    # --------------------------------

    verification = verifier.verify(

        parsed,

        concept,

        result,

    )

    # --------------------------------
    # Step Generator
    # --------------------------------

    steps = generate_steps(

        teacher_parsed,

        concept,

        result,

    )

    # --------------------------------
    # Formatter
    # --------------------------------

    formatted = format_solution(

        parsed,

        concept,

        result,

        steps,

    )



        # --------------------------------
    # Final Return
    # --------------------------------

    return {

        "success": True,

        "problem": original_question,

        "concept": concept.name,

        "difficulty": difficulty.level,

        "solver": result.get(
            "solver",
            "native",
        ),

        "verification": verification.message,

        "steps": steps.steps,

        "answer": formatted.answer,

        "cache_hit": False,

    }