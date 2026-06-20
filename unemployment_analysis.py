import pandas as pd

df = pd.read_csv("Unemployment in India.csv")

print("Dataset Shape:")
print(df.shape)
print("\nColumns:")
print(df.columns)

print("\nAverage Unemployment Rate:")
print(df[' Estimated Unemployment Rate (%)'].mean())

print("\nTop 10 States with Highest Unemployment:")
print(
    df.groupby('Region')[' Estimated Unemployment Rate (%)']
    .mean()
    .sort_values(ascending=False)
    .head(10)
)