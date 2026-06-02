# Fraud Scoring API Contract

## Endpoint

POST /score

## Request Example

```json
{
  "transaction_id": "TXN-1001",
  "amount": 450.25,
  "merchant_category": "electronics",
  "channel": "ecommerce",
  "customer_state": "TX",
  "merchant_state": "CA",
  "transaction_hour": 23,
  "velocity_1h": 7,
  "avg_customer_spend": 80.50,
  "device_match": false,
  "card_present": false
}
```

## Response Example

```json
{
  "transaction_id": "TXN-1001",
  "fraud_risk_score": 0.87,
  "decision": "decline",
  "risk_factors": [
    "high_amount_deviation",
    "high_velocity",
    "device_mismatch",
    "card_not_present"
  ]
}
```
