import pandas as pd
import joblib
from scipy.sparse import hstack

from src.preprocess import preprocess
from src.decision_engine import decision_engine
from src.uncertainty import get_uncertainty
from src.utils import generate_message


def run_pipeline(test_path, output_path):

    # Load test data
    df = pd.read_csv(test_path)
    df = preprocess(df)

    # =========================
    # LOAD MODELS
    # =========================
    tfidf = joblib.load("models/tfidf.pkl")
    preprocessor = joblib.load("models/preprocessor.pkl")
    model_state = joblib.load("models/state_model.pkl")
    model_intensity = joblib.load("models/intensity_model.pkl")

    # Load encoders (IMPORTANT)
    le_state = joblib.load("models/state_encoder.pkl")
    le_intensity = joblib.load("models/intensity_encoder.pkl")

    # =========================
    # FEATURE TRANSFORMATION
    # =========================
    X_text = tfidf.transform(df["journal_text"])
    X_meta = preprocessor.transform(df)
    X = hstack([X_text, X_meta])

    # =========================
    # PREDICTIONS
    # =========================

    # Predict encoded values
    state_pred_encoded = model_state.predict(X)
    intensity_pred_encoded = model_intensity.predict(X)

    # Decode back to original labels
    state_pred = le_state.inverse_transform(state_pred_encoded)
    intensity_pred = le_intensity.inverse_transform(intensity_pred_encoded)

    # Probabilities for uncertainty
    probs = model_state.predict_proba(X)

    confidence, uncertain_flag = get_uncertainty(probs)

    # =========================
    # DECISION + MESSAGE
    # =========================
    actions, timings, messages = [], [], []

    for i in range(len(df)):

        action, timing = decision_engine(
            state_pred[i],
            intensity_pred[i],
            df["stress_level"].iloc[i],
            df["energy_level"].iloc[i],
            df["time_of_day"].iloc[i],
            confidence[i]
        )

        message = generate_message(
            state_pred[i],
            action,
            intensity_pred[i]
        )

        actions.append(action)
        timings.append(timing)
        messages.append(message)

    # =========================
    # FINAL OUTPUT
    # =========================
    output = pd.DataFrame({
        "id": df["id"],
        "predicted_state": state_pred,
        "predicted_intensity": intensity_pred,
        "confidence": confidence,
        "uncertain_flag": uncertain_flag,
        "what_to_do": actions,
        "when_to_do": timings,
        "message": messages
    })

    output.to_csv(output_path, index=False)

    print("✅ Predictions saved successfully!")


if __name__ == "__main__":
    run_pipeline(
        test_path="data/arvyax_test_inputs_120.csv",
        output_path="outputs/predictions.csv"
    )