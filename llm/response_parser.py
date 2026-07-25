import json


class ResponseParser:

    def parse(
        self,
        response: str,
    ):

        response = response.strip()

        # Remove ```json
        if response.startswith("```json"):
            response = response.replace(
                "```json",
                "",
                1,
            )

        # Remove ```
        if response.endswith("```"):
            response = response[:-3]

        response = response.strip()

        try:

            return json.loads(
                response,
            )

        except Exception:

            return {

                "concept": "",

                "difficulty": "",

                "steps": [

                    response,

                ],

                "answer": "",

                "verification": "",

            }