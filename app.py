
import streamlit as st
import math

st.set_page_config(
    page_title="Electrical Verification Engine",
    page_icon="⚡",
    layout="centered"
)

st.title("⚡ Electrical Verification Engine")
st.caption("Three-phase power calculation and reference validation")

st.subheader("Electrical Inputs")

voltage = st.number_input("Voltage (V)", min_value=1.0, value=400.0)
current = st.number_input("Current (A)", min_value=0.1, value=10.0)
power_factor = st.number_input(
    "Power Factor",
    min_value=0.01,
    max_value=1.0,
    value=0.8
)

reference = st.number_input(
    "Reference Power (kW)",
    min_value=0.0,
    value=5.542563,
    format="%.6f"
)

tolerance = st.number_input(
    "Tolerance (kW)",
    min_value=0.0,
    value=0.01
)

if st.button("Verify Calculation", type="primary"):
    calculated = (
        math.sqrt(3) * voltage * current * power_factor / 1000
    )

    difference = abs(calculated - reference)

    percentage_error = (
        difference / abs(reference) * 100
        if reference != 0
        else (0 if difference == 0 else float("inf"))
    )

    st.divider()
    st.subheader("Verification Results")

    st.metric("Calculated Power", f"{calculated:.6f} kW")
    st.metric("Reference Power", f"{reference:.6f} kW")
    st.metric("Difference", f"{difference:.6f} kW")
    st.metric("Percentage Error", f"{percentage_error:.4f}%")

    if difference <= tolerance:
        st.success("PASS — Calculation Verified")
    else:
        st.error("FAIL — Reference Mismatch")

st.divider()
st.caption("Educational validation demo. Not for live electrical installation decisions.")
