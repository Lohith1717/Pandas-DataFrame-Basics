
import pandas as pd
import os

print("Current Folder:", os.getcwd())

file_path = "students_100.xlsx"

df = pd.read_excel(file_path, sheet_name="Students", engine="openpyxl")

print("\n===== First 5 Rows =====")
print(df.head())

print("\n===== Statistics =====")
print(df.describe())

df["Total"] = df[["Maths", "Science", "English"]].sum(axis=1)
df["Average"] = df["Total"] / 3

print("\n===== Top 5 Students =====")
print(df.sort_values("Average", ascending=False).head())

print("\n===== Department Wise Average =====")
print(df.groupby("Department")["Average"].mean())

df.to_excel("students_analysis_output.xlsx", index=False)

print("\nDone! Output saved as students_analysis_output.xlsx")