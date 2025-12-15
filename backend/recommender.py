# Recommendation engine

def score_restaurant(user_input, restaurant):
    score = 0
    user_input = user_input.lower()
    for tag in restaurant["tags"]:
        if tag in user_input:
            score += 2
    if restaurant["cuisine"].lower() in user_input:
        score += 2
    if "cheap" in user_input and restaurant["price"].lower() == "low":
        score += 1
    return score

def generate_reason(user_input, restaurant):
    reasons = []
    for tag in restaurant["tags"]:
        if tag in user_input:
            reasons.append(tag)
    if "cheap" in user_input and restaurant["price"].lower() == "low":
        reasons.append("budget-friendly")
    if "comfort" in user_input:
        reasons.append("comfort food")
    if reasons:
        return f"Recommended because you wanted {', '.join(reasons)}."
    return f"A popular choice for {restaurant['cuisine']} lovers."

