import random

AI_CONCEPTS = {
    "artificial intelligence": (
        "Artificial Intelligence (AI) enables machines "
        "to perform tasks that normally require human intelligence."
    ),

    "machine learning": (
        "Machine Learning (ML) enables systems to learn "
        "patterns from data and make predictions."
    ),

    "deep learning": (
        "Deep Learning uses multi-layered neural networks "
        "to learn complex patterns from data."
    ),

    "neural network": (
        "A Neural Network is a computational model inspired "
        "by interconnected neurons."
    ),

    "perceptron": (
        "A Perceptron is a simple artificial neuron that "
        "uses weights, bias and an activation function "
        "to produce an output."
    ),

    "nlp": (
        "Natural Language Processing enables computers "
        "to understand and process human language."
    )
}

def explain_ai_concept(concept):
    concept = concept.lower().strip()

    if concept in AI_CONCEPTS:
       return AI_CONCEPTS[concept]

    return "Sorry, I don't have an explanation for that concept."

class Perceptron:
    def __init__(self,learning_rate = 0.1,epochs = 10):
        self.learning_rate = learning_rate
        self.epochs = epochs

        self.weights = [ random.uniform(-1,1) for _ in range(2)]
        self.bias = random.uniform(-1,1)

    def activation(self,value):
        return 1 if value >= 0 else 0

    def predict(self,inputs):
        weighted_sum = sum(w*x for w,x in zip(self.weights,inputs)) + self.bias
        return self.activation(weighted_sum)

    def train(self,training_data):

        for epoch in range(self.epochs):

            total_error = 0

            for inputs,expected_output in training_data:

                prediction = self.predict(inputs)

                error = expected_output - prediction

                total_error += abs(error)

                for i in range(len(self.weights)):
                    self.weights[i] += self.learning_rate * total_error * inputs[i]

                self.bias += self.learning_rate * error

                if not total_error:
                    break

            return {
                    "weights": self.weights.copy(),
                    "bias": self.bias,
                    "epochs_completed": epoch + 1
                }

def demonstrate_perceptron():

        # AND gate training dataset

        training_data = [
            ([0,0] , 0),
            ([0,1] , 0),
            ([1,0] , 0),
            ([1,1] , 1)
        ]

        perceptron = Perceptron()

        predictions = []

        for inputs,expected in training_data:
            predicted = perceptron.predict(inputs)

            predictions.append(
                {
                    "input": inputs,
                    "expected": expected,
                    "predicted": predicted
                }
            )

        return {
            "training": training_data,
            "predictions": predictions
        }

def get_available_concepts():
        return list(AI_CONCEPTS.keys())