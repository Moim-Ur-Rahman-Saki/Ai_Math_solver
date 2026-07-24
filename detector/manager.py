from detector.math_detector import MathDetector

detector = MathDetector()


def detect_math_type(equations):

    return detector.detect(equations)