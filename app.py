from ocr.manager import extract_math_text

from solver.manager import (
    parse_equations,
    solve_equations,
)

from reasoning.manager import analyze
from formatter.manager import format_solution
from step_generator.manager import generate_steps
from cache.manager import CacheManager
from verification.manager import VerificationManager
from pipeline.manager import PipelineManager
from reasoning.tree_printer import print_tree
from llm.manager import LLMManager
def image_pipeline():

    image_path = input("\nImage Path: ").strip()

    equations = extract_math_text(image_path)

    return equations


def text_pipeline():

    print("\nEnter math expressions/equations.")
    print("Press Enter on an empty line to finish.\n")

    equations = []

    while True:

        line = input().strip()

        if line == "":
            break

        equations.append(line)

    return equations


def main():

    print("=" * 50)
    print("              AI Math Solver")
    print("=" * 50)

    print("\n1. Image")
    print("2. Text")

    choice = input("\nChoice: ").strip()

    if choice == "1":

        equations = image_pipeline()

    elif choice == "2":

        equations = text_pipeline()

    else:

        print("\nInvalid choice.")
        return

    if not equations:

        print("\nNo input found.")
        return

    print("\n========== INPUT ==========")

    for equation in equations:
        print(equation)

    # ----------------------------
    # Parse Equations
    # ----------------------------

    parsed = parse_equations(equations)

    # ----------------------------
    # Reasoning
    # ----------------------------
    pipeline = PipelineManager()

    metadata, features, concept, plan, execution, tree, score, difficulty = analyze(parsed)
    print("\n========== EXECUTION PLAN ==========")
    print(execution.execution_order)

    print("\n========== EXPRESSION TREE ==========")

    print_tree(tree)

    print("\n========== METADATA ==========")
    print(metadata)

    print("\n========== FEATURES ==========")
    print(features)

    print("\n========== CONCEPT ==========")
    print(concept)

    print("\n========== PLAN ==========")
    print(plan)

    print("\n========== COMPLEXITY ==========")
    print(score)

    print("\n========== DIFFICULTY ==========")
    print(difficulty.level)


    # ----------------------------
# Semantic Cache
# ----------------------------

    cache = CacheManager()

    verifier = VerificationManager()

    llm = LLMManager()

    # Canonical cache key

    cache_question = "\n".join(

        str(expression)

        for expression in parsed

    )

    cached = cache.search(
        cache_question,
    )

    if cached:

        print("\n========== CACHE HIT ==========")

        print("\nProblem:")
        print(cached.question)

        print("\nSteps:")

        for i, step in enumerate(cached.steps, start=1):
            print(f"{i}. {step}")

        print("\nAnswer:")
        print(cached.answer)

        return

    # ----------------------------
    # Parsed Equations
    # ----------------------------

    print("\n========== PARSED ==========")

    for equation in parsed:
        print(equation)

    # ----------------------------
    # Variables
    # ----------------------------

    print("\n========== VARIABLES ==========")
    print(metadata.variables)

    # ----------------------------
    # Solve
    # ----------------------------

    result = solve_equations(
        parsed,
        concept,
    )



    # ----------------------------
# LLM Fallback
# ----------------------------

    if not result.get("success"):

        print("\n========== LLM ==========")

        llm_result = llm.solve(

            question=cache_question,

            concept=concept.name,

            difficulty=difficulty.level,

            plan=plan.steps,

            mode="teacher",

        )




        print("\n========== AI SOLUTION ==========")

        print("\nConcept:")
        print(llm_result["concept"])

        print("\nDifficulty:")
        print(llm_result["difficulty"])

        print("\nSteps:")

        for i, step in enumerate(
            llm_result["steps"],
            start=1,
        ):
            print(f"{i}. {step}")

        print("\nVerification:")
        print(llm_result["verification"])

        print("\nAnswer:")
        print(llm_result["answer"])





        cache.save(

            question=cache_question,

            answer=llm_result["answer"],

            steps=llm_result["steps"],

            solver="gemini",

            difficulty=difficulty.level,

            verified=bool(
                llm_result.get("verification")
            ),

        )

        return





    verification = verifier.verify(
        parsed,
        concept,
        result,
    )

    print("\n========== SOLUTION ==========")
    print(result)

    # ----------------------------
    # Step Generator
    # ----------------------------

    steps = generate_steps(
    parsed,
    concept,
    result,
    )

   

    print("\n========== VERIFICATION ==========")
    print(verification.message)

    # ----------------------------
    # Formatter
    # ----------------------------

    formatted = format_solution(
    parsed,
    concept,
    result,
    steps,
    )
    # ----------------------------
# Save to Cache
# ----------------------------

    cache.save(

        question=cache_question,

        answer=formatted.answer,

        steps=formatted.steps,

        solver=result["solver"],

        difficulty=difficulty.level,

        verified=verification.verified,

    )

    print("\n========== FORMATTED ==========")

    print("\nProblem:")
    print(formatted.problem)

    print("\nSteps:")

    for i, step in enumerate(steps.steps, start=1):
        print(f"{i}. {step}")

    print("\nAnswer:")
    print(formatted.answer)


if __name__ == "__main__":
    main()