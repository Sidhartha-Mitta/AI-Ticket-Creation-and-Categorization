import pandas as pd

df = pd.read_csv("final_tickets.csv")

priority_counts = df["priority"].value_counts()

print(priority_counts)
