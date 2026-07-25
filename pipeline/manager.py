from cache.manager import CacheManager
from formatter.manager import format_solution
from reasoning.manager import analyze
from solver.manager import solve_equations
from step_generator.manager import generate_steps
from verification.manager import VerificationManager

from pipeline.models import PipelineResponse


class PipelineManager:

    def __init__(self):

        self.cache = CacheManager()

        self.verifier = VerificationManager()

    def run(
        self,
        equations,
        parsed,
    ):

        # ----------------------------
        # Reasoning
        # ----------------------------

        metadata, features, concept, plan, score, difficulty = analyze(parsed)

        # ----------------------------
        # Cache Search
        # ----------------------------

        question = "\n".join(equations)

        cached = self.cache.search(question)

        if cached:

            return PipelineResponse(

                cache_hit=True,

                cached=cached,

                metadata=None,

                features=None,

                concept=None,

                plan=None,

                score=0,

                difficulty=None,

                result=None,

                formatted=None,

                verification=None,

            )

        # ----------------------------
        # Solve
        # ----------------------------

        result = solve_equations(
            parsed,
            concept,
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
        # Verification
        # ----------------------------

        verification = self.verifier.verify(
            parsed,
            concept,
            result,
        )

        # ----------------------------
        # Cache Save
        # ----------------------------

        self.cache.save(

            question=question,

            answer=formatted.answer,

            steps=formatted.steps,

            solver=result["solver"],

            difficulty=difficulty.level,

            verified=verification.verified,

        )

        # ----------------------------
        # Response
        # ----------------------------

        return PipelineResponse(

            cache_hit=False,

            cached=None,

            metadata=metadata,

            features=features,

            concept=concept,

            plan=plan,

            score=score,

            difficulty=difficulty,

            result=result,

            formatted=formatted,

            verification=verification,

        )