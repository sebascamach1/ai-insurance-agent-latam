"""AI Agente de Seguros LATAM: demo local con contenido ficticio."""
import json
import sys
from pathlib import Path

import streamlit as st

APP_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(APP_DIR))
from mock_automation_engine import build_demo_task
from sample_forms import DEMO_FORM_FIELDS
from ui_components_demo import lead_summary_card

ROOT = APP_DIR.parent


def load_sample(name):
    return json.loads((ROOT / "sample_data" / name).read_text(encoding="utf-8"))


st.set_page_config(page_title="AI Agente de Seguros LATAM", layout="wide")
st.title("AI Agente de Seguros LATAM")
st.caption("Demo educativa con contenido ficticio. No conecta canales ni envía mensajes.")

leads = load_sample("fake_leads.json")
lead = st.selectbox("Lead demo", leads, format_func=lambda item: item["name"])
task = build_demo_task(lead)
lead_summary_card(lead, task)

st.subheader("Formulario demo")
for field in DEMO_FORM_FIELDS:
    st.text_input(field, key=field)

st.subheader("Productos demo")
for product in load_sample("fake_products.json"):
    st.write(f"- **{product['name']}** — {product['purpose']}")

st.info("Los productos, datos, tareas y workflows de esta demo son ficticios.")
