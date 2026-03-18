# 🧠 ArvyaX ML Assignment — Human-Aware Emotional Guidance System

## 🎯 Objective

This project goes beyond traditional machine learning.

It aims to:
- Understand human emotional state from noisy, real-world inputs
- Predict emotional intensity
- Make meaningful decisions (what to do + when)
- Guide users toward better mental states

---

## ⚠️ Problem Nature

This is NOT a standard classification task.

Challenges include:
- Noisy and ambiguous text
- Missing and inconsistent metadata
- Conflicting signals
- Imperfect labels

To handle this, we designed a **hybrid ML + reasoning system**.

---

## 🏗️ System Architecture

User Input (Text + Metadata)  
↓  
Feature Processing (TF-IDF + Encoded Metadata)  
↓  
ML Models  
- Emotional State (Classification)  
- Intensity (Ordinal Classification)  
↓  
Uncertainty Estimation  
↓  
Decision Engine (Context-aware logic)  
↓  
Final Output (Action + Timing + Confidence)

---

## 🤖 Modeling Approach

### Emotional State
- Model: XGBoost Classifier  
- Input: Text + metadata  

### Intensity
- Treated as **ordinal classification (1–5)**  
- Reason: More robust to noisy labels compared to regression  

---

## 🧠 Feature Engineering

### Text Features
- TF-IDF (unigrams + bigrams)

### Metadata Features
- Stress level
- Energy level
- Sleep hours
- Time of day
- Previous mood
- Face emotion hint

### Insight:
- Text provides primary emotional signal  
- Metadata provides **contextual grounding**

---

## ⚠️ Uncertainty Modeling

We explicitly model uncertainty:

- Confidence = max predicted probability  
- uncertain_flag = 1 if confidence < 0.6  

### Key Insight:
Uncertainty increases when:
- Text is very short ("ok", "fine")
- Signals conflict (happy text + high stress)
- Reflection quality is low

👉 System becomes conservative under uncertainty.

---

## 🧩 Decision Engine (Core Innovation)

The system uses a rule-based reasoning layer.

Inputs:
- predicted state
- intensity
- stress
- energy
- time of day
- confidence

### Example Decisions:
- High stress + high intensity → box breathing (now)
- Low energy → rest or light planning
- High energy + focus → deep work

👉 Designed to mimic **human reasoning**, not just prediction.

---

## 🧪 Ablation Study

| Model | Performance |
|------|----------|
| Text Only | Lower |
| Text + Metadata | Higher |

### Insight:
Metadata significantly improves performance in ambiguous cases.

---

## ❗ Error Analysis Summary

Major failure cases:
- Ambiguous text ("I’m fine")
- Very short inputs
- Conflicting signals
- Noisy labels

### Key Learning:
Model struggles when emotional cues are implicit.

---

## 📱 Edge Deployment Plan

- Model: Logistic Regression / small XGBoost  
- Size: < 50MB  
- Latency: < 100ms  
- Runs on-device  

### Optimization:
- ONNX conversion  
- Quantization  

### Tradeoff:
- Slight accuracy drop  
- Better speed + privacy  

---

## 🛡️ Robustness Handling

| Problem | Solution |
|--------|--------|
| Short text | fallback to metadata |
| Missing values | imputation |
| Conflicting signals | uncertainty flag |

---

## 💡 Key Insights

- “In emotional AI, uncertainty is more important than accuracy.”
- “A wrong recommendation is worse than no recommendation.”
- “Metadata stabilizes predictions when text is unreliable.”

---

## ▶️ How to Run

```bash
pip install -r requirements.txt
python src/train.py
python main.py