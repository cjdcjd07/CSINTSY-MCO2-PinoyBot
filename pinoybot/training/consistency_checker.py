import pandas as pd

df = pd.read_csv("C:/Users/James/Downloads/VS Code Files/CSINTSY/CSINTSY-MCO2-PinoyBot/pinoybot/training/final_dataset.csv")

# Find rows where the three columns don't match
different = df[
    (df["Group 1"] != df["Group 2"]) |
    (df["Group 2"] != df["Group 3"])
]

print(different.to_string())
print("Number of differing rows:", len(different))

# Export differing rows to a new CSV
different.to_csv("differences.csv", index=False)

print("Exported to differences.csv!")