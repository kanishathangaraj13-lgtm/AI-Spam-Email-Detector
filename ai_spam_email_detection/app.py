import os
from pathlib import Path
import joblib
from flask import Flask, render_template, request, flash
from dotenv import load_dotenv
from db import initialize_database, save_prediction, get_recent_history

load_dotenv()
ROOT = Path(__file__).resolve().parent
MODEL_PATH = ROOT / "models" / "spam_model.joblib"

app = Flask(__name__)
app.secret_key = os.getenv("FLASK_SECRET_KEY", "development-key-change-me")

def load_model():
    if not MODEL_PATH.exists():
        raise FileNotFoundError(
            "The trained model is missing. Run: python train_model.py"
        )
    return joblib.load(MODEL_PATH)

model = None

@app.route("/", methods=["GET", "POST"])
def index():
    global model
    result = None
    probability = None
    email_text = ""

    if request.method == "POST":
        email_text = request.form.get("email_text", "").strip()

        if not email_text:
            flash("Please enter an email message first.", "error")
        elif len(email_text) > 10000:
            flash("Please keep the email under 10,000 characters.", "error")
        else:
            try:
                if model is None:
                    model = load_model()

                prediction = model.predict([email_text])[0]
                probabilities = model.predict_proba([email_text])[0]
                spam_index = list(model.classes_).index("spam")
                probability = float(probabilities[spam_index]) * 100
                result = prediction

                save_prediction(email_text, prediction, probability)
            except Exception as error:
                app.logger.exception("Prediction or database operation failed")
                flash(
                    "Could not complete detection. Check your model and MySQL setup. "
                    f"Details: {error}",
                    "error"
                )

    try:
        history = get_recent_history()
    except Exception as error:
        app.logger.exception("Could not load history")
        history = []
        flash("Detection works only when MySQL is running and configured.", "error")

    return render_template(
        "index.html",
        result=result,
        probability=probability,
        email_text=email_text,
        history=history
    )

@app.route("/health")
def health():
    return {"status": "ok"}

if __name__ == "__main__":
    try:
        initialize_database()
        print("MySQL database is ready.")
    except Exception as error:
        print("MySQL setup failed:", error)
        print("Check that MySQL Server is running and your .env details are correct.")
        raise

    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 8080)), debug=False)
