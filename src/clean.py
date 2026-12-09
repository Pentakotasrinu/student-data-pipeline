import pandas as pd
df = pd.read_csv("data/student.csv")

print("Original Data: ")
print(df)

df=df.drop_duplicates()
df["marks"] = df["marks"].fillna(0)
df.to_csv("data/cleaned_students.csv", index=False)
print("Data cleaning completed")

