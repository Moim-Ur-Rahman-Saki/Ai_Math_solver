from ocr.manager import extract_math_text
from tkinter import Tk
from tkinter.filedialog import askopenfilename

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
from output.manager import OutputManager
from config import DEBUG_MODE
def image_pipeline():

    root = Tk()
    root.withdraw()

    image_path = askopenfilename(
        title="Select a Math Image",
        filetypes=[
            ("Images", "*.png *.jpg *.jpeg *.bmp *.webp")
        ],
    )

    if not image_path:
        return []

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
    output = OutputManager()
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
    # ----------------------------
# Original Question
# ----------------------------

    original_question = "\n".join(
        equations,
    )
    if DEBUG_MODE:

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

    metadata, features, concept, plan, execution, tree, score, difficulty = analyze(
        equations,
        parsed,
    )
    if DEBUG_MODE:

        
        print(execution.execution_order)

        print("\n========== EXPRESSION TREE ==========")

        print_tree(tree)

        
        print(metadata)

        
        print(features)

        
        print(concept)

        
        print(plan)

        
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

    original_question = "\n".join(equations)

    cache_key = "\n".join(
        str(expression)
        for expression in parsed
    )

    cached = cache.search(
        cache_key,
    )
    if cached:
        print("CACHE HIT")
    else:
        print("CACHE MISS")
    if cached:

        output.show_problem(
            original_question,
        )

        output.show_solution(
            cached.steps,
        )

        output.show_answer(
            cached.answer,
        )

        return

    # ----------------------------
    # Parsed Equations
    # ----------------------------

    if DEBUG_MODE:

        

        for equation in parsed:
            print(equation)

        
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

        if DEBUG_MODE:
            print("\n========== LLM ==========")

        llm_result = llm.solve(

            question=original_question,

            concept=concept.name,

            difficulty=difficulty.level,

            plan=plan.steps,

            mode="teacher",

        )

        



        output.show_problem(
            original_question,
        )

        output.show_concept(
            llm_result["concept"],
        )

        output.show_difficulty(
            llm_result["difficulty"],
        )

        output.show_solution(
            llm_result["steps"],
        )

        output.show_verification(
            llm_result["verification"],
        )

        output.show_answer(
            llm_result["answer"],
        )





        cache.save(

            question=original_question,

            cache_key=cache_key,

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

    

    # ----------------------------
    # Step Generator
    # ----------------------------

    steps = generate_steps(
    parsed,
    concept,
    result,
    )

   

    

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

    

    output.show_problem(
        original_question,
    )

    output.show_solution(
        steps.steps,
    )

    output.show_verification(
        verification.message,
    )

    output.show_answer(
        formatted.answer,
    )


if __name__ == "__main__":
    main()