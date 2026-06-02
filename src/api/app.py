from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

app = FastAPI(title="Credit Card Fraud Detection API")


class TransactionRequest(BaseModel):
    transaction_id: str
    amount: float
    merchant_category: str
    channel: str
    customer_state: str
    merchant_state: str
    transaction_hour: int
    velocity_1h: int
    avg_customer_spend: float
    device_match: bool
    card_present: bool


class FraudScoreResponse(BaseModel):
    transaction_id: str
    fraud_risk_score: float
    decision: str
    risk_factors: List[str]


def rule_based_demo_score(txn: TransactionRequest) -> tuple[float, list[str]]:
    score = 0.05
    factors = []

    if txn.amount > txn.avg_customer_spend * 3:
        score += 0.25
        factors.append("high_amount_deviation")
    if txn.velocity_1h >= 5:
        score += 0.25
        factors.append("high_velocity")
    if not txn.device_match:
        score += 0.20
        factors.append("device_mismatch")
    if not txn.card_present:
        score += 0.15
        factors.append("card_not_present")
    if txn.transaction_hour <= 5:
        score += 0.10
        factors.append("late_night_transaction")
    if txn.customer_state != txn.merchant_state:
        score += 0.05
        factors.append("geographic_mismatch")

    return min(score, 0.99), factors


def decision_from_score(score: float) -> str:
    if score >= 0.85:
        return "decline"
    if score >= 0.70:
        return "analyst_review"
    if score >= 0.40:
        return "step_up_authentication"
    return "approve"


@app.post("/score", response_model=FraudScoreResponse)
def score_transaction(txn: TransactionRequest):
    score, factors = rule_based_demo_score(txn)
    return FraudScoreResponse(
        transaction_id=txn.transaction_id,
        fraud_risk_score=round(score, 3),
        decision=decision_from_score(score),
        risk_factors=factors,
    )
