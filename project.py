
import streamlit as st
import pandas as pd
import kagglehub
import glob
import os

st.title("IPL Data Analysis")

# Load Dataset from Kaggle
path = kagglehub.dataset_download(
    "chaitu20/ipl-dataset2008-2025"
)

files = glob.glob(
    os.path.join(path, "**", "*.csv"),
    recursive=True
)

# Read original dataset
df = pd.read_csv(files[0])

st.success("Dataset Downloaded Successfully!")

# Reduce Dataset to 50%
df = df.sample(frac=0.5, random_state=42)

# Save reduced dataset
df.to_csv("IPL_small.csv", index=False)

# Display file size
size = os.path.getsize("IPL_small.csv") / (1024 * 1024)

st.success(f"50% Dataset Ready! File Size: {size:.2f} MB")

# Number Input
n = st.number_input(
    "Enter number of rows",
    min_value=1,
    value=5
)

# 1. Head
if st.button("Head"):
    st.write(df.head(int(n)))

# 2. Tail
if st.button("Tail"):
    st.write(df.tail(int(n)))

# 3. Null Values
if st.button("Null Values"):
    st.write(df.isnull().sum())

# 4. Mean
if st.button("Mean"):
    st.write(
        df.select_dtypes(include="number").mean()
    )

# 5. Dataset Information
if st.button("Dataset Info"):
    st.write("Shape:", df.shape)
    st.write("Columns:", df.columns.tolist())
    st.write("Data Types:")
    st.write(df.dtypes)
