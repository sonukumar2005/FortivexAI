
def analyze_sentiment(message: str):

    text = message.lower()

    positive_words = [
        "interested", "excellent", "great",
        "love", "helpful", "buy", "purchase"
    ]

    negative_words = [
        "expensive", "bad", "not interested",
        "disappointed", "problem"
    ]

    positive = sum(word in text for word in positive_words)
    negative = sum(word in text for word in negative_words)

    if positive > negative:
        sentiment = "Positive"
    elif negative > positive:
        sentiment = "Negative"
    else:
        sentiment = "Neutral"

    return sentiment