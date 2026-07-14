"""Scoring ficticio y educativo; no usar para decisiones reales."""


def score_lead(lead):
    score = sum((30 if lead.get("budget_ready") else 0, 25 if lead.get("goal_defined") else 0, 25 if lead.get("requested_call") else 0, 20 if lead.get("recent_reply") else 0))
    return {"score": score, "label": "Hot" if score >= 70 else "Warm" if score >= 35 else "Cold"}
