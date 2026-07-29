from math_core.input_normalizer import InputNormalizer


normalizer = InputNormalizer()


def normalize_input(equations):

    normalized = []

    for equation in equations:

        normalized.append(
            normalizer.normalize(
                equation,
            )
        )

    return normalized