import json


class ResponseParser:

    def parse(
        self,
        response: str,
    ):

        response = response.strip()

        # Remove markdown json block
        if response.startswith("```json"):
            response = response.replace(
                "```json",
                "",
                1,
            )

        if response.startswith("```"):
            response = response.replace(
                "```",
                "",
                1,
            )

        if response.endswith("```"):
            response = response[:-3]

        response = response.strip()

        try:

            data = json.loads(response)

        except Exception:

            return {

                "concept": "",

                "difficulty": "",

                "steps": [

                    response,

                ],

                "verification": "",

                "answer": "",

            }

        # -------------------------
        # Safe Defaults
        # -------------------------

        data.setdefault(
            "concept",
            "",
        )

        data.setdefault(
            "difficulty",
            "",
        )

        data.setdefault(
            "steps",
            [],
        )

        data.setdefault(
            "verification",
            "",
        )

        data.setdefault(
            "answer",
            "",
        )

        # steps string হলে list বানাও

        if isinstance(
            data["steps"],
            str,
        ):

            data["steps"] = [

                data["steps"]

            ]

        return data