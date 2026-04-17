import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

def run():
    os.makedirs("images", exist_ok=True)

    df = pd.read_csv("data/raw/employee_data.csv")

    # Performance Distribution
    sns.countplot(x='performance', data=df)
    plt.title("Performance Distribution")
    plt.savefig("images/performance_distribution.png")
    plt.clf()

    # Correlation Heatmap
    plt.figure(figsize=(8,5))
    sns.heatmap(df.corr(numeric_only=True), annot=True)
    plt.title("Correlation Heatmap")
    plt.savefig("images/correlation_heatmap.png")
    plt.clf()

    print("✅ Analysis done")