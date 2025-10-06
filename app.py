from flask import Flask, render_template, request, jsonify
import book  # Import your recommendation logic

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/recommend", methods=["POST"])
def recommend():
    data = request.json
    user_input = data.get("text", "")
    emotion = book.detect_emotion(user_input)  # Fixed function name
    recommendations = book.recommend_books(emotion, 5)  # Fixed function name
    book_titles = [rec["title"] for rec in recommendations]
    return jsonify({"recommendations": book_titles, "emotion": emotion})

if __name__ == "__main__":
    app.run(debug=True)