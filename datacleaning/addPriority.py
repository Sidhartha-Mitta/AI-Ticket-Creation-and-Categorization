import re
import pandas as pd
from sklearn.preprocessing import LabelEncoder

def clean_text(text):
    text = str(text).lower()
    text = re.sub(r"http\S+", "", text)
    text = re.sub(r"[^a-z\s]", "", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text

def assign_priority(text):
    text = text.lower()
    words = text.split()

    high_keywords = [
        "not working", "failed", "error", "down", "crash",
        "unable", "cannot", "no internet", "network",
        "server", "login failed", "access denied",
        "blocked", "urgent", "emergency"
    ]

    medium_keywords = [
        "slow", "install", "update", "software",
        "issue", "problem", "request",
        "setup", "configuration", "performance"
    ]

    high_hits = sum(1 for k in high_keywords if k in text)
    medium_hits = sum(1 for k in medium_keywords if k in text)

    # High priority: strong signal
    if high_hits >= 1:
        return "High"

    # Medium priority: needs stronger evidence
    if medium_hits >= 2:
        return "Medium"

    # Escalate only long descriptive tickets
    if len(words) > 15:
        return "Medium"

    return "Low"

def generate_final_csv(input_csv, output_csv):
    df = pd.read_csv(input_csv)

    df["clean_text"] = df["text"].apply(clean_text)
    df["priority"] = df["clean_text"].apply(assign_priority)

    category_encoder = LabelEncoder()
    df["category_label"] = category_encoder.fit_transform(df["category"])

    priority_encoder = LabelEncoder()
    df["priority_label"] = priority_encoder.fit_transform(df["priority"])

    df.to_csv(output_csv, index=False)

    print("\n📊 Priority Distribution:")
    print(df["priority"].value_counts())

    print("\n✅ Final CSV generated:", output_csv)

if __name__ == "__main__":
    generate_final_csv("./all_tickets_processed_improved_v3.csv", "final_tickets.csv")
