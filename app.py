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
st.title("Contract Structure Tool")

num_dates = st.number_input("Number of Open Dates", min_value=1, value=3)
span = st.number_input("Span (Months)", min_value=1, value=6)
interval = st.selectbox("Month Interval", [1, 3])
start_date = st.date_input("Start Date", value=datetime.today())

# --- Generate contracts (Y axis) ---
contracts = []
months = []

for i in range(span):
    m = (start_date.month - 1 + i * interval) % 12 + 1
    y = start_date.year + (start_date.month - 1 + i * interval) // 12
    name, code = month_map[m]
    label = f"{y} {name} ({code})"
    contracts.append(label)
    months.append((y, m))

# --- Generate open dates (allow duplicates) ---
open_dates = [start_date + timedelta(days=i) for i in range(num_dates)]

# --- Create table ---
df = pd.DataFrame(index=contracts, columns=range(num_dates))

st.write("### Input Positions (1, -1, etc.)")
df = st.data_editor(df, num_rows="fixed")

# --- Contract Type Detection ---
def detect_type(values):
    vals = [int(v) for v in values if pd.notna(v) and v != 0]

    if vals == [1, -1] or vals == [-1, 1]:
        return "Spread"
    if vals == [1, -2, 1] or vals == [-1, 2, -1]:
        return "Fly"
    if vals == [1, -1, -1, 1] or vals == [-1, 1, 1, -1]:
        return "Condor"
    if vals == [1, -3, 3, -1] or vals == [-1, 3, -3, -1]:
        return "Combo"
    return "Custom"

# --- Display header (Date + Type) ---
st.write("### Results")

for i in range(num_dates):
    col_data = df[i].dropna().tolist()
    contract_type = detect_type(col_data)

    st.write(f"Date: {open_dates[i]}")
    st.write(f"Type: {contract_type}")
    st.write("---")
