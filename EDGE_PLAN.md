# 📱 Edge Deployment Plan

## 🎯 Goal
Deploy the system on-device for real-time inference.

---

## 🧠 Model Choice

- Logistic Regression (lightweight)
- Small XGBoost

---

## ⚙️ Optimization

- Convert models to ONNX
- Apply quantization
- Reduce feature size (limit TF-IDF)

---

## 📦 Model Size

- Target: < 50MB

---

## ⚡ Latency

- Target: < 100ms per prediction

---

## 📱 Deployment Platform

- Android / iOS
- Offline inference

---

## 🔄 Tradeoffs

| Factor | Tradeoff |
|------|--------|
| Accuracy | Slight decrease |
| Speed | Significant improvement |
| Privacy | Fully local (no API calls) |

---

## 🛡️ Robustness Strategy

### Short Text
Use metadata fallback

### Missing Values
Use median / default imputation

### Conflicting Signals
Use uncertainty flag

---

## 🚀 Future Improvements

- Use small transformer (distilled)
- Personalization layer
- Continual learning on device