import streamlit as st
import pandas as pd
from datetime import datetime, timedelta

# Month mapping
month_map = {
    1: ("January", "F"), 2: ("February", "G"), 3: ("March", "H"),
    4: ("April", "J"), 5: ("May", "K"), 6: ("June", "M"),
    7: ("July", "N"), 8: ("August", "Q"), 9: ("September", "U"),
    10: ("October", "V"), 11: ("November", "X"), 12: ("December", "Z")
}

# --- UI ---
st.title("Contract Risk Tool")

num_dates = st.number_input("Number of Open Dates", min_value=1, value=3)
span = st.number_input("Span (Months)", min_value=1, value=6)
start_date = st.date_input("Start Date", value=datetime.today())

# --- Generate contracts (Y axis) ---
contracts = []
for i in range(span):
    m = (start_date.month + i - 1) % 12 + 1
    y = start_date.year + (start_date.month + i - 1) // 12
    name, code = month_map[m]
    contracts.append(f"{y} {name} ({code})")

# --- Generate open dates (X axis) ---
open_dates = [start_date + timedelta(days=i) for i in range(num_dates)]

# --- Create table ---
df = pd.DataFrame(index=contracts, columns=open_dates)

st.write("### Input Positions (1, -1, etc.)")
df = st.data_editor(df, num_rows="fixed")

# --- Contract Type Detection ---
def detect_type(values):
    vals = [v for v in values if v != 0 and pd.notna(v)]
    if vals == [1, -1] or vals == [-1, 1]:
        return "Spread"
    if vals in ([1, -2, 1], [-1, 2, -1]):
        return "Fly"
    if vals in ([1, -1, -1, 1], [-1, 1, 1, -1]):
        return "Condor"
    if vals in ([1, -3, 3, -1], [-1, 3, -3, -1]):
        return "Combo"
    return "Custom"

# --- Show results ---
st.write("### Contract Type per Open Date")

for col in df.columns:
    values = df[col].dropna().tolist()
    st.write(f"{col} → {detect_type(values)}")
