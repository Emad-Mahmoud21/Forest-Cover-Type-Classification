# 🌲 Forest Cover Type Classification

Multi-class classification of **7 forest cover types** from cartographic features (UCI Covertype, ~581K samples), comparing a neural network with tree-based models, plus a Streamlit showcase app.

## Results (test set, 116K samples)
| Model | Accuracy | F1 (weighted) |
|---|---|---|
| Neural Network (Keras) | 77.95% | 78.5% |
| XGBoost | 79.49% | 80.1% |
| **Random Forest** ✅ | **90.08%** | **90.3%** |

## Steps
EDA → preprocessing & scaling → class imbalance handled with **SMOTE** → train 3 models → compare → save best model.

## Run
```bash
pip install -r requirements.txt
streamlit run app.py
```
> The trained Random Forest (~470 MB) is not included — re-train with the notebook.

**Dataset:** [UCI Covertype](https://archive.ics.uci.edu/dataset/31/covertype)

## Tech
Python · scikit-learn · XGBoost · TensorFlow/Keras · imbalanced-learn · Streamlit

---
**Author:** Emad Mahmoud · [LinkedIn](https://www.linkedin.com/in/emad-mahmoud-09ab0a28a) · [GitHub](https://github.com/Emad-Mahmoud21)
