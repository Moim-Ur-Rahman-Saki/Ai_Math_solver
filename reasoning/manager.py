from reasoning.ast_analyzer import ASTAnalyzer
from reasoning.feature_extractor import FeatureExtractor
from reasoning.concept_detector import ConceptDetector
from reasoning.planner import Planner
from reasoning.complexity import ComplexityAnalyzer
from reasoning.classifier import DifficultyClassifier


analyzer = ASTAnalyzer()
extractor = FeatureExtractor()
detector = ConceptDetector()
planner = Planner()
complexity = ComplexityAnalyzer()
classifier = DifficultyClassifier()


def analyze(parsed):

    # AST Analysis
    metadata = analyzer.analyze(parsed)

    # Feature Extraction
    features = extractor.extract(metadata)

    # Concept Detection
    concept = detector.detect(
        metadata,
        features,
    )

    # Reasoning Plan
    plan = planner.create_plan(concept)

    # Complexity Analysis
    score = complexity.analyze(
        metadata,
        features,
        plan,
    )

    # Difficulty Classification
    difficulty = classifier.classify(score)

    return (
        metadata,
        features,
        concept,
        plan,
        score,
        difficulty,
    )