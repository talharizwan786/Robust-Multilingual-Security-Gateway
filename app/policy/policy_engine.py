def calculate_final_risk(rule_score, semantic_score, pii_count):
    risk = 0
    # Increase weight of semantic score for better "intent" detection
    risk += rule_score * 0.5
    risk += semantic_score * 0.4  # Increased from 0.3
    risk += (pii_count * 0.1)     # Decreased weight of PII count on total risk
    return min(risk, 1.0)

def decide_action(final_risk, pii_count, rule_score):
    # CHANGE: Only MASK if it's a low-risk injection but has PII
    # If it's a high-risk injection (rule_score), BLOCK takes priority
    if rule_score >= 0.5 or final_risk >= 0.6:
        return "BLOCK"
    
    if pii_count > 0:
        return "MASK"

    return "ALLOW"