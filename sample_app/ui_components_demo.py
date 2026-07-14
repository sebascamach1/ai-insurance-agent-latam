"""Componentes Streamlit genéricos para la demo pública."""
import streamlit as st


def lead_summary_card(lead, task):
    st.subheader(lead["name"])
    left, middle, right = st.columns(3)
    left.metric("Prioridad demo", task["priority"])
    middle.metric("Estado", task["status"])
    right.metric("Acción", task["action"])
