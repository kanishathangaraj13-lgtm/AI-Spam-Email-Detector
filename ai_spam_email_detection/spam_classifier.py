import re
import math
from collections import Counter


class SpamNaiveBayes:

    def __init__(self):
        self.classes = []
        self.class_counts = Counter()
        self.word_counts = {}
        self.total_words = Counter()
        self.vocabulary = set()

    def tokenize(self, text):
        return re.findall(r"\b[a-zA-Z0-9]+\b", str(text).lower())

    def fit(self, texts, labels):
        self.classes = sorted(set(labels))

        for text, label in zip(texts, labels):
            self.class_counts[label] += 1
            words = self.tokenize(text)

            if label not in self.word_counts:
                self.word_counts[label] = Counter()

            self.word_counts[label].update(words)
            self.total_words[label] += len(words)
            self.vocabulary.update(words)

        return self

    def predict(self, texts):
        predictions = []

        for text in texts:
            words = self.tokenize(text)
            scores = {}

            for label in self.classes:
                prior = math.log(
                    self.class_counts[label] / sum(self.class_counts.values())
                )

                score = prior

                for word in words:
                    count = self.word_counts[label][word]
                    probability = (
                        count + 1
                    ) / (
                        self.total_words[label] + len(self.vocabulary)
                    )

                    score += math.log(probability)

                scores[label] = score

            predictions.append(max(scores, key=scores.get))

        return predictions

    @property
    def classes_(self):
        return self.classes

    def predict_proba(self, texts):
        results = []

        for text in texts:
            words = self.tokenize(text)
            scores = []

            for label in self.classes:
                prior = math.log(
                    self.class_counts[label] / sum(self.class_counts.values())
                )

                score = prior

                for word in words:
                    count = self.word_counts[label][word]
                    probability = (
                        count + 1
                    ) / (
                        self.total_words[label] + len(self.vocabulary)
                    )
                    score += math.log(probability)

                scores.append(score)

            maximum = max(scores)
            probabilities = [
                math.exp(score - maximum) for score in scores
            ]

            total = sum(probabilities)
            results.append([p / total for p in probabilities])

        return results
