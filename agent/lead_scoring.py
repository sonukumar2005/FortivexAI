
def calculate_lead_score(message: str):

    text = message.lower()
    score = 0

    # Budget indicators
    if any(word in text for word in ["budget", "$", "₹"]):
        score += 25

    # Purchase intent
    if any(word in text for word in [
        "buy", "purchase", "need", "looking for"
    ]):
        score += 25

    # Business size
    if any(word in text for word in [
        "employees", "company", "business", "team"
    ]):
        score += 25

    # Urgency
    if any(word in text for word in [
        "urgent", "immediately", "this week"
    ]):
        score += 25

    if score >= 75:
        status = "Hot"
    elif score >= 40:
        status = "Warm"
    else:
        status = "Cold"

    return {
        "score": score,
        "status": status
    }