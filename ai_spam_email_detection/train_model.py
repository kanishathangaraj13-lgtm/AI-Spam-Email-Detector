from pathlib import Path
import csv
import random
import joblib

from spam_classifier import SpamNaiveBayes

ROOT = Path(__file__).resolve().parent
DATASET_PATH = ROOT / "dataset" / "emails.csv"
MODEL_PATH = ROOT / "models" / "spam_model.joblib"


def main():

    if not DATASET_PATH.exists():
        raise FileNotFoundError("emails.csv not found")

    with open(DATASET_PATH, "r", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)
        data = list(reader)

    if not data or not {"text", "label"}.issubset(reader.fieldnames or []):
        raise ValueError("CSV must contain text and label columns")

    data = [
        (row["text"].strip(), row["label"].strip().lower())
        for row in data
        if row.get("text") and row.get("label")
        and row["label"].strip().lower() in ["spam", "ham"]
    ]

    if len(data) < 10 or len(set(label for _, label in data)) != 2:
        raise ValueError("Need at least 10 emails with spam and ham labels")

    # Split data into training and testing sets
    random.seed(42)
    random.shuffle(data)

    train_data = []
    test_data = []

    for label in ["spam", "ham"]:
        group = [item for item in data if item[1] == label]
        test_count = max(1, int(len(group) * 0.25))
        if len(group) > 1:
            test_count = min(test_count, len(group) - 1)
        else:
            test_count = 0

        test_data.extend(group[:test_count])
        train_data.extend(group[test_count:])

    X_train = [text for text, label in train_data]
    y_train = [label for text, label in train_data]

    X_test = [text for text, label in test_data]
    y_test = [label for text, label in test_data]

    # Train Naive Bayes model
    model = SpamNaiveBayes()
    model.fit(X_train, y_train)

    # Test predictions
    predictions = model.predict(X_test)

    correct = sum(
        actual == predicted
        for actual, predicted in zip(y_test, predictions)
    )

    accuracy = correct / len(y_test) if y_test else 0

    # Save model
    MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(model, MODEL_PATH)

    print("Training completed successfully!")
    print(f"Training rows: {len(X_train)}")
    print(f"Testing rows: {len(X_test)}")
    print(f"Accuracy: {accuracy:.2%}")
    print(f"Model saved to: {MODEL_PATH}")


if __name__ == "__main__":
    main()
