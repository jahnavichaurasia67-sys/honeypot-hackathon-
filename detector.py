SCAM_KEYWORDS = ["account blocked", "verify", "urgent", "click", "upi", "otp", "pay", "bank", "link"]
def detect_scam(message):
    text = message.lower()
    score = sum(1 for k in SCAM_KEYWORDS if k in text)
    return {
        "is_scam": score >= 2,
        "confidence": round(min(score/5,1.0), 2)
    }