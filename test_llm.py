from llm.manager import LLMManager


llm = LLMManager()

result = llm.solve(

    question="Solve 2*x+5=15",

    concept="Linear Equation",

    difficulty="Easy",

    plan=[
        "Simplify Equation",
        "Isolate Variable",
        "Verify Solution",
    ],

)

print(result)