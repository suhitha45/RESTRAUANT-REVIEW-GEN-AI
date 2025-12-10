import joblib
from flask import Flask, request, render_template, jsonify
from datetime import datetime

app = Flask(__name__, static_url_path='/static', static_folder='static')

# Load model + vectorizer
model = joblib.load("model/review_model.pkl")
tfidf = joblib.load("model/tfidf_vectorizer.pkl")

# ---------------- Context Processor ----------------
@app.context_processor
def inject_now():
    return {"now": datetime.utcnow}

# ---------------- Routes ----------------
@app.route("/")
def root():
    return render_template("index.html", review_text=None, result=None)

@app.route("/index")
def index_page():
    return render_template("index.html")

@app.route("/home")
def home_page():
    return render_template("home.html")




@app.route("/about")
def about_page():
    return render_template("about.html")



# ---------------- ML Prediction (Form) ----------------
@app.route("/predict", methods=["POST"])
def predict():
    review_text = request.form["review_text"]
    vector = tfidf.transform([review_text])
    prediction = model.predict(vector)[0]
    return render_template(
        "index.html",
        review_text=review_text,
        result=prediction
    )

# ---------------- ML Prediction (API) ----------------
@app.route("/api/predict", methods=["POST"])
def api_predict():
    data = request.get_json()
    review = data.get("review", "")
    vector = tfidf.transform([review])
    prediction = model.predict(vector)[0]
    label = "Positive" if prediction == 1 else "Negative"
    return jsonify({"prediction": label})

# ---------------- Run App ----------------
if __name__ == "__main__":
    app.run(debug=True)
