"""Workflow simulado: crea una recomendación local sin enviar nada."""
from mock_lead_score import score_lead


def build_demo_task(lead):
    label = score_lead(lead)["label"]
    action = {"Hot": "Proponer una llamada demo", "Warm": "Compartir educación demo", "Cold": "Solicitar un dato básico demo"}[label]
    return {"lead": lead["name"], "priority": label, "action": action, "status": "simulado"}
