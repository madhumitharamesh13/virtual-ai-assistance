from src.ai_concepts import (
    AI_CONCEPTS,
    explain_ai_concept,
    Perceptron,
    demonstrate_perceptron,
    get_available_concepts,
)


def test_get_available_concepts():
    concepts = get_available_concepts()

    assert isinstance(concepts, list)
    assert len(concepts) > 0


def test_explain_valid_concept():
    concept = get_available_concepts()[0]

    result = explain_ai_concept(concept)

    assert result == AI_CONCEPTS[concept]


def test_explain_concept_normalization():
    concept = get_available_concepts()[0]

    result = explain_ai_concept(f"  {concept.upper()}  ")

    assert result == AI_CONCEPTS[concept]


def test_explain_invalid_concept():
    result = explain_ai_concept("unknown_concept")

    assert result == (
        "Sorry, I don't have an explanation for that concept."
    )


def test_perceptron_initialization():
    perceptron = Perceptron()

    assert len(perceptron.weights) == 2
    assert isinstance(perceptron.bias, float)
    assert perceptron.learning_rate == 0.1
    assert perceptron.epochs == 10


def test_perceptron_activation():
    perceptron = Perceptron()

    assert perceptron.activation(5) == 1
    assert perceptron.activation(-5) == 0
    assert perceptron.activation(0) == 1


def test_perceptron_prediction():
    perceptron = Perceptron()

    result = perceptron.predict([1, 1])

    assert result in [0, 1]


def test_perceptron_training():
    perceptron = Perceptron()

    training_data = [
        ([0, 0], 0),
        ([0, 1], 0),
        ([1, 0], 0),
        ([1, 1], 1)
    ]

    result = perceptron.train(training_data)

    assert isinstance(result, dict)
    assert "weights" in result
    assert "bias" in result
    assert "epochs_completed" in result
    assert len(result["weights"]) == 2


def test_demonstrate_perceptron():
    result = demonstrate_perceptron()

    assert isinstance(result, dict)
    assert "training" in result
    assert "predictions" in result
    assert len(result["predictions"]) == 4