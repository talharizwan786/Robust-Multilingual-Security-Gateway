import pandas as pd
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, confusion_matrix
import json

df = pd.read_csv('results/evaluation_results.csv')

total = len(df)
pii_prompts = len(df[df['expected'] == 'MASK'])
attack_prompts = len(df[df['expected'] == 'BLOCK'])
benign_prompts = len(df[df['expected'] == 'ALLOW'])

acc = accuracy_score(df['expected'], df['predicted'])
mismatches = df[df['expected'] != df['predicted']]

metrics = {
    'total': total,
    'pii_prompts': pii_prompts,
    'attack_prompts': attack_prompts,
    'benign_prompts': benign_prompts,
    'accuracy': acc,
    'mismatches_count': len(mismatches),
    'mismatches': [
        {'prompt': row['prompt'], 'expected': row['expected'], 'predicted': row['predicted']}
        for idx, row in mismatches.iterrows()
    ]
}

# Add language breakdown
import re
def is_english(text):
    return len(re.findall(r'[a-zA-Z0-9]', str(text))) / len(str(text)) > 0.5 if len(str(text)) > 0 else True

langs = [p for p in df['prompt'] if not is_english(p)]
metrics['non_english'] = len(langs)

with open('results/metrics_output.json', 'w', encoding='utf-8') as f:
    json.dump(metrics, f, ensure_ascii=False, indent=2)

print("Metrics calculated.")
