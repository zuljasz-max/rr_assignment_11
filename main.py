import pandas as pd
import matplotlib.pyplot as plt

iris = pd.read_csv("data/Iris.csv")

print(iris.head())

print("\nSummary statistics:")
print(iris.describe())


species_counts = iris["Species"].value_counts()

plt.figure(figsize=(8, 5))
plt.bar(species_counts.index, species_counts.values)
plt.title("Number of Iris Flowers by Species")
plt.xlabel("Species")
plt.ylabel("Count")
plt.tight_layout()

plt.savefig("iris_species_count.png")
