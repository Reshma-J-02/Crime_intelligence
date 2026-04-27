import pandas as pd
import os

data = {
    "crime_keyword": ["theft", "robbery", "assault"],
    "post_timestamp": ["2024-01-01", "2024-01-02", "2024-01-03"],
    "location": ["London", "Manchester", "Birmingham"],
    "sentiment_score": [0.2, -0.5, 0.1]
}

df = pd.DataFrame(data)

os.makedirs("data/bronze/social", exist_ok=True)
df.to_csv("data/bronze/social/social_data.csv", index=False)

print("Social data saved!")