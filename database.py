import streamlit as st
import pandas as pd
import psycopg2

st.title("🏥 MedTech Patient Dashboard")

# PostgreSQL connection
from database_config import DB_CONFIG
conn = psycopg2.connect(**DB_CONFIG)

query = "SELECT * FROM patients"

df = pd.read_sql(query, conn)

st.subheader("Patient Records")

st.dataframe(df)