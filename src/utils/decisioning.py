def decision_from_score(score: float) -> str:
    if score >= 0.85:
        return "decline"
    if score >= 0.70:
        return "analyst_review"
    if score >= 0.40:
        return "step_up_authentication"
    return "approve"
