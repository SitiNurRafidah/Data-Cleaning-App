import warnings
warnings.filterwarnings("ignore")

import streamlit as st
import pandas as pd
import io

# ---------------------------------------------------------------------
# STREAMLIT PAGE CONFIG
# ---------------------------------------------------------------------
st.set_page_config(page_title="Data Cleaning App", layout="wide")

# ---------------------------------------------------------------------
# SINGLE DATASET STORAGE
# ---------------------------------------------------------------------
if "df" not in st.session_state:
    st.session_state.df = None
    st.session_state.cleaned_df = None
    st.session_state.filename = ""

# ---------------------------------------------------------------------
# UPLOAD SECTION
# ---------------------------------------------------------------------
st.title("Data Cleaning App")

uploaded_file = st.file_uploader("Upload CSV or Excel file", type=["csv", "xlsx"])

if uploaded_file:
    try:
        if uploaded_file.name.endswith(".csv"):
            st.session_state.df = pd.read_csv(uploaded_file)
        else:
            st.session_state.df = pd.read_excel(uploaded_file)

        st.session_state.cleaned_df = st.session_state.df.copy()
        st.session_state.filename = uploaded_file.name

        st.success(f"File uploaded: {uploaded_file.name}")
        st.subheader("Preview of Dataset")
        st.dataframe(st.session_state.df.head())

    except Exception as e:
        st.error(f"Error reading file: {e}")

# ---------------------------------------------------------------------
# DATA CLEANING SECTION
# ---------------------------------------------------------------------
if st.session_state.df is not None:
    df = st.session_state.cleaned_df

    st.subheader("Missing Values")
    st.write(df.isnull().sum())

    st.subheader("Duplicate Records")
    st.write(df.duplicated().sum())

    # Button to remove missing values (drop rows with any missing value)
    if st.button("Remove Missing Values (Drop Rows)"):
        df = df.dropna()
        st.session_state.cleaned_df = df
        st.success("Missing values removed.")
        st.dataframe(df.head())

    # Button to handle missing values using interpolation
    if st.button("Handle Missing Values (Interpolate)"):
        df = df.interpolate(method="linear")
        st.session_state.cleaned_df = df
        st.success("Missing values handled using interpolation.")
        st.dataframe(df.head())

    # Button to remove duplicate rows
    if st.button("Remove Duplicate Records"):
        df = df.drop_duplicates()
        st.session_state.cleaned_df = df
        st.success("Duplicate records removed.")
        st.dataframe(df.head())

    # Button to download cleaned file
    if st.session_state.cleaned_df is not None:
        st.subheader("Download Cleaned File")
        buffer = io.BytesIO()
        st.session_state.cleaned_df.to_csv(buffer, index=False)
        buffer.seek(0)
        st.download_button(
            label="Download Cleaned CSV",
            data=buffer,
            file_name=f"cleaned_{st.session_state.filename}",
            mime="text/csv"
        )
