from reasoning.ast_analyzer import ASTAnalyzer
from reasoning.feature_extractor import FeatureExtractor
from reasoning.concept_detector import ConceptDetector
from reasoning.planner import Planner
from reasoning.complexity import ComplexityAnalyzer
from reasoning.classifier import DifficultyClassifier
from reasoning.expression_tree import ExpressionTree



ast_analyzer = ASTAnalyzer()
feature_extractor = FeatureExtractor()
concept_detector = ConceptDetector()
planner = Planner()
complexity = ComplexityAnalyzer()
classifier = DifficultyClassifier()
tree_builder = ExpressionTree()


def analyze(
    raw_input,
    parsed,
):


# ----------------------------
# Raw Input Analysis
# ----------------------------

    raw_text = "\n".join(raw_input).lower()

    # ----------------------------
    # Metadata
    # ----------------------------

    metadata = ast_analyzer.analyze(parsed)

    # ----------------------------
    # Features
    # ----------------------------

    features = feature_extractor.extract(metadata)

    # ----------------------------
    # Concept Detection
    # ----------------------------

    concept = concept_detector.detect(
        metadata,
        features,
        raw_text,
    )

    # ----------------------------
    # Reasoning Plan
    # ----------------------------

    plan, execution = planner.create_plan(
        metadata,
        concept,
        raw_text,
    )

    # ----------------------------
    # Expression Tree
    # ----------------------------

    if metadata.expressions:

        tree = tree_builder.build(
            metadata.expressions[0]
        )

    else:

        tree = []

    # ----------------------------
    # Complexity
    # ----------------------------

    score = complexity.analyze(
        metadata,
        features,
        plan,
    )

    # ----------------------------
    # Difficulty
    # ----------------------------

    difficulty = classifier.classify(score)

    return (
        metadata,
        features,
        concept,
        plan,
        execution,
        tree,
        score,
        difficulty,
    )