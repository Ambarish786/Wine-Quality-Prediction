from flask import Flask, render_template, request
import pickle
import numpy as np

app = Flask(__name__)

model = pickle.load(open("model.pkl", "rb"))

# Feature list with ranges
features = [
    ("fixed_acidity", 4, 16),
    ("volatile_acidity", 0, 2),
    ("citric_acid", 0, 1),
    ("residual_sugar", 0, 15),
    ("chlorides", 0, 0.6),
    ("free_sulfur_dioxide", 0, 80),
    ("total_sulfur_dioxide", 0, 300),
    ("density", 0.990, 1.005),
    ("pH", 2.5, 4),
    ("sulphates", 0.2, 2),
    ("alcohol", 8, 15),
]

history = []

@app.route("/")
def home():
    return render_template(
        "index.html",
        features=features,
        prediction=None,
        inputs={},
        history=history
    )

@app.route("/predict", methods=["POST"])
def predict():
    values = []
    inputs = {}

    for feature, _, _ in features:
        val = float(request.form[feature])
        values.append(val)
        inputs[feature] = val

    proba = model.predict_proba([values])[0]
    bad_percent = round(proba[0] * 100, 2)
    good_percent = round(proba[1] * 100, 2)
    prediction = model.predict([values])[0]
    label = "Good Wine" if prediction == 1 else "Bad Wine"
    color = "green" if prediction == 1 else "red"

    history.append({
        "inputs": inputs,
        "prediction": prediction
    })

    return render_template(
        "index.html",
        features=features,
        prediction=float(prediction),
        label=label,
        color=color,
        inputs=inputs,
        history=history,
        good_percent=good_percent,
        bad_percent=bad_percent
    )

if __name__ == "__main__":
    app.run(debug=True)
