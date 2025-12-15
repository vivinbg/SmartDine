from flask import Flask, request, jsonify
from flask_cors import CORS
import random
import json

from nlp import clean_text
from recommender import score_restaurant, generate_reason
from context import add_to_history

app = Flask(__name__)
CORS(app)

# Load restaurants from JSON
with open("restaurants.json", "r") as f:
    restaurants = json.load(f)

@app.route("/chat", methods=["POST"])
def chat():
    user_message = clean_text(request.json.get("message", ""))
    scored = []

    for r in restaurants:
        s = score_restaurant(user_message, r)
        if s > 0:
            scored.append((s, r))

    # Sort by score + rating
    scored.sort(key=lambda x: (x[0], x[1]["rating"]), reverse=True)
    final = []

    for _, r in scored[:5]:
        reason = generate_reason(user_message, r)
        response = {
            "name": r["name"],
            "cuisine": r["cuisine"],
            "price": r["price"],
            "rating": r["rating"],
            "location": r["location"],
            "tags": r["tags"],
            "reason": reason
        }
        final.append(response)
        add_to_history(user_message, response)

    return jsonify(final)

@app.route("/surprise", methods=["GET"])
def surprise():
    r = random.choice(restaurants)
    return jsonify({
        "name": r["name"],
        "cuisine": r["cuisine"],
        "price": r["price"],
        "rating": r["rating"],
        "location": r["location"],
        "tags": r["tags"]
    })

if __name__ == "__main__":
    app.run(debug=True)
