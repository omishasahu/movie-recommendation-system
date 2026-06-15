from flask import Flask, render_template, request, jsonify
from movie_engine import MovieRecommender

app = Flask(__name__)
recommender = MovieRecommender()

@app.route("/")
def index():
    genres = recommender.get_all_genres()
    return render_template("index.html", genres=genres)

@app.route("/recommend", methods=["POST"])
def recommend():
    data = request.get_json()
    genre = data.get("genre", "")
    mood = data.get("mood", "")
    min_rating = float(data.get("min_rating", 0))
    results = recommender.recommend(genre=genre, mood=mood, min_rating=min_rating)
    return jsonify(results)

@app.route("/search", methods=["POST"])
def search():
    data = request.get_json()
    query = data.get("query", "").lower()
    results = recommender.search(query)
    return jsonify(results)

if __name__ == "__main__":
    app.run(debug=True)
