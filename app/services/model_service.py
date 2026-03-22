from transformers import pipeline
from cachetools import TTLCache

cache = TTLCache(maxsize=100, ttl=300)

classifier = None  # not loaded yet


def get_model():
    global classifier
    if classifier is None:
        classifier = pipeline(
            "sentiment-analysis",
            model="distilbert-base-uncased-finetuned-sst-2-english"
        )
    return classifier


def predict_sentiment(text: str):
    if not text.strip():
        raise ValueError("Empty input")

    if text in cache:
        return cache[text]

    model = get_model()
    result = model(text)[0]

    output = {
        "label": result["label"],
        "score": result["score"]
    }

    cache[text] = output
    return output
