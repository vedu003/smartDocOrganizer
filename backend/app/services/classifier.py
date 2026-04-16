def classify(text):
    text = text.lower()

    if "invoice" in text:
        return "invoice"
    elif "policy number" in text:
        return "insurance"
    elif "aadhaar" in text:
        return "id"
    else:
        return "other"