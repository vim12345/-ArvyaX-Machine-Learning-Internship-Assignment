import pandas as pd
import joblib

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, LabelEncoder
from scipy.sparse import hstack
from xgboost import XGBClassifier

from src.preprocess import preprocess


def train():

    # Load data
    df = pd.read_csv("data/Sample_arvyax_reflective_dataset.csv")
    df = preprocess(df)

    # =========================
    # TEXT FEATURES
    # =========================
    tfidf = TfidfVectorizer(max_features=3000, ngram_range=(1, 2))
    X_text = tfidf.fit_transform(df["journal_text"])

    # =========================
    # METADATA FEATURES
    # =========================
    meta_features = [
        "ambience_type",
        "time_of_day",
        "previous_day_mood",
        "face_emotion_hint",
    ]

    num_features = [
        "duration_min",
        "sleep_hours",
        "energy_level",
        "stress_level",
    ]

    preprocessor = ColumnTransformer([
        ("cat", OneHotEncoder(handle_unknown="ignore"), meta_features),
        ("num", "passthrough", num_features)
    ])

    X_meta = preprocessor.fit_transform(df)

    # Combine features
    X = hstack([X_text, X_meta])

    # =========================
    # LABEL ENCODING (FIX)
    # =========================

    # Emotional State
    le_state = LabelEncoder()
    y_state = le_state.fit_transform(df["emotional_state"])

    # Intensity
    le_intensity = LabelEncoder()
    y_intensity = le_intensity.fit_transform(df["intensity"])

    # =========================
    # MODEL TRAINING
    # =========================

    model_state = XGBClassifier(n_estimators=150, max_depth=6)
    model_state.fit(X, y_state)

    model_intensity = XGBClassifier(n_estimators=150)
    model_intensity.fit(X, y_intensity)

    # =========================
    # SAVE EVERYTHING
    # =========================

    joblib.dump(model_state, "models/state_model.pkl")
    joblib.dump(model_intensity, "models/intensity_model.pkl")
    joblib.dump(tfidf, "models/tfidf.pkl")
    joblib.dump(preprocessor, "models/preprocessor.pkl")

    # Save encoders (IMPORTANT)
    joblib.dump(le_state, "models/state_encoder.pkl")
    joblib.dump(le_intensity, "models/intensity_encoder.pkl")

    print("✅ Training completed and models saved!")


if __name__ == "__main__":
    train()