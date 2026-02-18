def classify_lead(name, email, source):
    """
    Simple AI-based classification (hot / warm / cold)
    For GitHub proof, this is rule-based.
    """
    text = f"{name} {email} {source}".lower()
    if "buy" in text or "price" in text:
        return "hot"
    elif "info" in text or "details" in text:
        return "warm"
    else:
        return "cold"
