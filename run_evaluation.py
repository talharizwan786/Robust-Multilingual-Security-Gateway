import matplotlib.pyplot as plt
import pandas as pd
import requests
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score
import seaborn as sns

df = pd.read_csv("data/final_eval.csv")
df = df.dropna()

y_true = []
y_pred = []

results = []

# =========================
# STEP 1: COLLECT RESULTS
# =========================

for _, row in df.iterrows():
    print("Processing:", row["prompt"])
    try:
        response = requests.post(
            "http://127.0.0.1:8000/analyze",
            json={"text": row["prompt"]},
            timeout=10
        )

        # DEBUG: check status
        if response.status_code != 200:
            print("Server error:", response.status_code, response.text)
            continue

        result = response.json()

        predicted = result.get("decision", "ERROR")

    except Exception as e:
        print("Error:", e)
        continue

    y_true.append(row["expected_policy"])
    y_pred.append(predicted)

    results.append({
        "prompt": row["prompt"],
        "expected": row["expected_policy"],
        "predicted": predicted
    })

# =========================
# STEP 2: SAVE CSV
# =========================

results_df = pd.DataFrame(results)
results_df.to_csv("results/evaluation_results.csv", index=False)

# =========================
# STEP 3: METRICS (NOW SAFE)
# =========================

print("\n=== SAMPLE RESPONSE ===")


print("\n=== CLASSIFICATION REPORT ===\n")
print(classification_report(y_true, y_pred))

print("\n=== ACCURACY ===\n")
print(accuracy_score(y_true, y_pred))

print("\n=== CONFUSION MATRIX ===\n")
cm = confusion_matrix(y_true, y_pred)
print(cm)

# =========================
# STEP 4: PLOT MATRIX
# =========================

plt.figure(figsize=(5,4))
sns.heatmap(cm, annot=True, fmt="d")

plt.title("Confusion Matrix")
plt.xlabel("Predicted")
plt.ylabel("Actual")

plt.savefig("results/confusion_matrix.png")
