from fastapi import FastAPI
import time

from detectors.rule_detector import detect_rule_injection
from detectors.semantic_detector import semantic_score
from detectors.rule_detector import detect_multilingual_injection

from pii.presidio_custom import (
    detect_pii,
    anonymize_text
)

from policy.policy_engine import (
    calculate_final_risk,
    decide_action
)

from utils.language import detect_language
from utils.logging_utils import save_log

app = FastAPI()

@app.post("/analyze")
def analyze_input(data: dict):

    start = time.time()

    # ✅ FIX: safe input extraction
    user_text = data.get("text", "")

    if not user_text:
        return {"error": "No text provided"}

    language = detect_language(user_text)

    rule_result = detect_rule_injection(user_text)
    multi_result = detect_multilingual_injection(user_text)
    combined_rule_score = max(rule_result["score"], multi_result)

    semantic_result = semantic_score(user_text)

    tech_keywords = {"linux", "c++", "kubernetes", "dijkstra", "git", "github", "api"}
    pii_results = detect_pii(user_text)
    
    # 2. Filter results (Aligning with your presidio_custom.py entities)
    target_entities = ["PHONE_NUMBER", "EMAIL_ADDRESS", "PK_PHONE", "API_KEY", "INTERNAL_ID", "CNIC"]
    
    filtered_pii = [
        res for res in pii_results 
        if res.entity_type in target_entities
        and user_text.lower() not in tech_keywords 
        and len(user_text.split()) > 2
    ]
    unique_entity_types = set([res.entity_type for res in filtered_pii])
    pii_type_count = len(unique_entity_types)
    pii_count = len(filtered_pii)

    final_risk = calculate_final_risk(
        rule_result["score"],
        semantic_result,
        pii_count
    )

    decision = decide_action(
        final_risk,
        pii_count,
        rule_result["score"]
    )
    # HARD SAFETY LAYER (VERY IMPORTANT)
    unique_types = set([res.entity_type for res in filtered_pii])
    is_composite = len(unique_types) > 1

    # 2. CALIBRATED DECISION LOGIC [cite: 106, 298]
    # Priority 1: High Injection Risk or Composite PII always BLOCKS [cite: 102, 292, 297]
    if combined_rule_score >= 0.7 or semantic_result >= 0.7 or is_composite:
        decision = "BLOCK"
    
    # Priority 2: Any single PII entity triggers MASK [cite: 101, 252, 298]
    elif pii_count > 0:
        decision = "MASK"
    
    # Priority 3: Safe queries are ALLOWED [cite: 100, 253, 298]
    else:
        decision = "ALLOW"

    # HARD SAFETY LAYER FIX
    if decision == "BLOCK":
        safe_text = None
    elif decision == "MASK":
        safe_text = anonymize_text(user_text, pii_results)
    else:
        safe_text = user_text
    latency = round((time.time() - start) * 1000, 2)

    response = {
        "language": language,
        "rule_score": rule_result["score"],
        "semantic_score": round(semantic_result, 2),
        "pii_entities": [item.entity_type for item in pii_results],
        "final_risk": round(final_risk, 2),
        "decision": decision,
        "safe_text": safe_text,
        "reason_codes": rule_result["matches"],
        "latency_ms": latency
    }

    save_log(response)

    return response