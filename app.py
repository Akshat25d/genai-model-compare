from flask import Flask, render_template, request
from chains import compare_models

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def home():
    question, level, results = "", "beginner", []
    if request.method == "POST":                      # form was submitted
        question = request.form["question"].strip()
        level = request.form["level"]
        if question:
            results = compare_models(question, level)
    return render_template("index.html", question=question,
                           level=level, results=results)


if __name__ == "__main__":
    app.run(debug=True)