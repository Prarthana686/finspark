from ai.correlation_engine import correlate
from ai.risk_engine import calculate_risk
from ai.recommendation_engine import recommend
from ai.attack_classifier import classify_attack
from ai.explain_engine import explain


def predict():

    investigations = correlate()

    results = []

    for item in investigations:

        risk = calculate_risk(item)

        attack = classify_attack(item)

        recommendations = recommend(
            risk["risk_level"]
        )

        explanation = explain(item)

        results.append({

            "user": item["user"],

            "risk_score": risk["risk_score"],

            "risk_level": risk["risk_level"],

            "attack_type": attack,

            "confidence": 98,

            "explanation": explanation,

            "recommendations": recommendations

        })

    return results