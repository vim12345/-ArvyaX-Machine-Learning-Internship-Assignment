import pandas as pd

def preprocess(df):
    num_cols = ["duration_min","sleep_hours","energy_level","stress_level"]
    cat_cols = ["ambience_type","time_of_day","previous_day_mood","face_emotion_hint"]

    df[num_cols] = df[num_cols].fillna(df[num_cols].median())
    df[cat_cols] = df[cat_cols].fillna("unknown")
    df["journal_text"] = df["journal_text"].fillna("")

    return df
