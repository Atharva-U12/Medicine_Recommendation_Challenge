from flask import Flask, render_template, request
from app.recommender import recommend_alternatives

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/recommend", methods=["POST"])
def recommend():
    brand_name = request.form.get("brand_name")

    if not brand_name:
        return render_template("result.html", message="Please enter a medicine name")

    results = recommend_alternatives(brand_name)

    if results is None or results.empty:
        return render_template("result.html", message="No results found")

    results_list = results.to_dict(orient="records")

    return render_template("result.html", results=results_list)


if __name__ == "__main__":
    app.run(debug=True)