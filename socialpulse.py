"""Transparent keyword-based baseline classifiers used by SocialPulse."""
import re

POSITIVE = {
    "amazing", "brilliant", "delicious", "smooth", "love", "loved", "great",
    "excellent", "happy", "helpful", "fantastic", "good", "beautiful",
    "convenient", "impressed", "recommend", "consistently", "surprisingly",
    "nice", "fast", "quick", "rich", "favourite",
}
NEGATIVE = {
    "late", "disappointed", "expensive", "confusing", "increased", "high",
    "frustrating", "failed", "problem", "missing", "slow", "difficult",
    "unclear", "waste", "sold", "long", "not", "again", "cancel", "fees",
}
TOPICS = {
    "Product & taste": {"coffee", "taste", "flavour", "blend", "latte", "decaf", "quality", "oat"},
    "Delivery": {"delivery", "arrived", "order", "fees", "restock"},
    "Customer support": {"support", "service", "refund", "respond"},
    "Pricing & value": {"price", "prices", "expensive", "value", "cost"},
    "Website & checkout": {"website", "checkout", "payment", "discount", "subscription", "cancel"},
    "Packaging & sustainability": {"packaging", "recyclable", "reusable", "sustainability", "waste"},
}

def tokens(text):
    """Normalise text to lowercase and extract simple word tokens."""
    return re.findall(r"[a-z']+", str(text).lower())

def sentiment(text):
    """Classify text by comparing counts of positive and negative keywords."""
    words = tokens(text)
    positive = sum(word in POSITIVE for word in words)
    negative = sum(word in NEGATIVE for word in words)
    if positive > negative:
        return "Positive"
    if negative > positive:
        return "Negative"
    return "Neutral"
