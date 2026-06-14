import streamlit as st
import pandas as pd
import numpy as np
import re
from datetime import datetime

st.set_page_config(page_title="SafetyHawk FRI Dashboard", layout="wide")

# -----------------------------
# Hazard classification logic
# -----------------------------
def classify_hazard(text):
    text = text.lower()

    if any(word in text for word in ["gas", "chemical", "leak", "toxic", "h2s", "ammonia"]):
        return "Chemical", "Chemical"
    elif any(word in text for word in ["fall", "slip", "trip", "dropped", "impact", "collision"]):
        return "Kinetic", "Mechanical"
    elif any(word in text for word in ["fire", "hot", "burn", "steam", "explosion"]):
        return "Thermal", "Thermal"
    else:
        return "General", "Unknown"


# -----------------------------
# Simple NLP leading indicators
# -----------------------------
def extract_indicators(text):
    indicators = []
    patterns = {
        "fatigue": r"\bfatigue|tired|sleepy\b",
        "procedure deviation": r"\bshortcut|bypassed|ignored procedure\b",
        "equipment issue": r"\bmalfunction|broken|failure\b",
        "communication gap": r"\bmiscommunication|unclear|confused\b",
    }

    for key, pattern in patterns.items():
        if re.search(pattern, text.lower()):
            indicators.append(key)

    return indicators


# -----------------------------
# Facility Risk Index (FRI)
# -----------------------------
def compute_fri(indicators, hazard_type):
    base = 30

    # hazard weighting
    hazard_weight = {
        "Chemical": 35,
        "Kinetic": 30,
        "Thermal": 25,
        "General": 10
    }

    fri = base + hazard_weight.get(hazard_type, 10)

    # add risk per indicator
    fri += len(indicators) * 8

    return min(100, fri)


# -----------------------------
# App UI
# -----------------------------
st.title("⚠️ SafetyHawk – Facility Risk Intelligence (FRI) System")

st.markdown("Paste near-miss or observation reports below:")

input_text = st.text_area("Near-miss Report Input", height=200)

if st.button("Analyze Risk") and input_text.strip():

    hazard_cat, energy_type = classify_hazard(input_text)
    indicators = extract_indicators(input_text)
    fri = compute_fri(indicators, hazard_cat)

    # -----------------------------
    # Output
    # -----------------------------
    col1, col2, col3 = st.columns(3)

    col1.metric("Hazard Category", hazard_cat)
    col2.metric("Energy Type", energy_type)
    col3.metric("FRI Score", f"{fri}/100")

    st.subheader("🔍 Leading Indicators Detected")
    if indicators:
        st.write(indicators)
    else:
        st.write("No strong indicators detected")

    # -----------------------------
    # Interventions
    # -----------------------------
    st.subheader("🛠️ Recommended Controls")

    if fri > 80:
        st.error("⚠️ STOP WORK REVIEW REQUIRED – High Risk Activity Detected")

    st.markdown("""
    - Toolbox Talk: hazard awareness & procedural discipline  
    - PTW Update: verify isolation & energy control steps  
    - Inspection Trigger: check PPE, gas detectors, and critical tools  
    - Coaching: reinforce safe work sequencing and fatigue awareness  
    """)

    # -----------------------------
    # Pattern simulation
    # -----------------------------
    st.subheader("📊 Pattern Insight (Simulated)")
    st.write("Recurring trend: Similar reports observed during night shift operations at high workload periods.")

    # -----------------------------
    # Dashboard
    # -----------------------------
    st.subheader("📈 Weekly Leading Indicator Snapshot")

    data = pd.DataFrame({
        "Day": ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"],
        "Near Miss Count": np.random.randint(2, 12, 7)
    })

    st.line_chart(data.set_index("Day"))