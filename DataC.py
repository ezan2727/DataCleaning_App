import streamlit as st
import pandas as pd

st.title("🧹 Data Cleaning App")
st.write("🔍 Upload A **CSV** or an Excel file to explore your data interactively")

# a.) Upload CSV/Excel
uploaded_file = st.file_uploader("Upload CSV or Excel file", type=["csv","xlsx"])

if uploaded_file is not None:
    # Read file
    if uploaded_file.name.endswith('.csv'):
        df = pd.read_csv(uploaded_file)
    else:
        df = pd.read_excel(uploaded_file)

    st.success("File successfully loaded!")
    st.write("### 📊 Preview of Data")
    st.write("Here is a quick look at the first few rows of your dataset.")
    st.dataframe(df.head())
    st.divider()

    # b.) Show missing values and duplicates
    st.write("### 📋 Missing Values per Column")
    st.write("This table shows how many missing values exist in each column.")
    st.dataframe(df.isnull().sum())

    st.write("### 📮 Duplicate Records Count")
    st.write("This shows the total number of duplicate rows in your dataset.")
    st.write(f"Total duplicate rows: {df.duplicated().sum()}")
    st.divider()

    # c.) Dropdown menu for cleaning actions
    st.write("### 🔖 Choose Cleaning Action")
    st.write("Select one of the cleaning options below and click 'Apply Action'.")
    action = st.selectbox(
        "Choose Cleaning Action",
        ["None", "Remove Missing Values", "Handle Missing Values (Fill)", "Remove Duplicates"]
    )

    # d.) Apply action when button clicked
    if st.button("Apply Action"):
        if action == "Remove Missing Values":
            df = df.dropna()
            st.success("Missing values removed!")
            st.dataframe(df.head())

        elif action == "Handle Missing Values (Fill)":
            for col in df.columns:
                if df[col].dtype in ['float64','int64']:
                    df[col].fillna(df[col].mean(), inplace=True)
                else:
                    df[col].fillna(df[col].mode()[0], inplace=True)
            st.success("Missing values handled (filled)!")
            st.dataframe(df.head())

        elif action == "Remove Duplicates":
            df = df.drop_duplicates()
            st.success("Duplicate records removed!")
            st.dataframe(df.head())

        else:
            st.info("No action selected.")

    # e.) Provide clean file to download
    st.write("### 📥 Download Cleaned File")
    st.write("Click the button below to download your cleaned dataset as a CSV file.")
    cleaned_file = df.to_csv(index=False).encode('utf-8')
    st.download_button(
        label="Download Cleaned CSV",
        data=cleaned_file,
        file_name="cleaned_file.csv",
        mime="text/csv"
    )