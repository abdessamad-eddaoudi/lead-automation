def generate_followup(name, status):
    """
    Generate follow-up message based on lead status.
    """
    if status == "hot":
        return f"Hi {name}, thanks for your interest! We'll contact you shortly."
    elif status == "warm":
        return f"Hi {name}, thanks for reaching out. We'll follow up soon."
    else:
        return f"Hi {name}, thank you for your message."
