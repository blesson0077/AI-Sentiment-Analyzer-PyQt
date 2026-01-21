_sentiment_pipeline = None

def analyze_sentiment(text: str) -> str:
    """
    Analyze sentiment using a real AI model.
    Lazy loading to avoid DLL issues in EXE.
    """
    global _sentiment_pipeline

    if _sentiment_pipeline is None:
        import torch
        from transformers import pipeline

        _sentiment_pipeline = pipeline(
            "sentiment-analysis",
            device=-1  # force CPU
        )

    result = _sentiment_pipeline(text)[0]

    label = result["label"]
    score = result["score"]

    if label == "POSITIVE":
        return f"Positive 🙂 (confidence: {score:.2f})"
    elif label == "NEGATIVE":
        return f"Negative 🙁 (confidence: {score:.2f})"
    else:
        return f"{label} (confidence: {score:.2f})"
