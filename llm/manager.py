from llm.gemini import GeminiProvider
from llm.prompt_builder import PromptBuilder
from llm.response_parser import ResponseParser


class LLMManager:

    def __init__(self):

        self.provider = GeminiProvider()

        self.builder = PromptBuilder()

        self.parser = ResponseParser()

    def solve(

        self,

        question,

        concept="",

        difficulty="",

        plan=None,

        mode="teacher",

    ):

        prompt = self.builder.build(

            mode=mode,

            question=question,

            concept=concept,

            difficulty=difficulty,

            plan=plan,

        )

        response = self.provider.generate(

            prompt,

        )

        return self.parser.parse(

            response,

        )