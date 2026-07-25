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

    question = "\n".join(equations)

    cached = cache.search(question)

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
            question=question,
            answer=formatted.answer,
            steps=formatted.steps,
            solver=result["solver"],
            difficulty=difficulty.level,
            verified=verification.verified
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