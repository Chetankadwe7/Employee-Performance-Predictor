import pandas as pd
import numpy as np
import os

def run():
    os.makedirs("data/raw", exist_ok=True)

    np.random.seed(42)
    n = 500

    df = pd.DataFrame({
        "age": np.random.randint(22, 60, n),
        "experience": np.random.randint(1, 20, n),
        "training_hours": np.random.randint(0, 100, n),
        "attendance": np.random.uniform(0.7, 1.0, n),
        "feedback_score": np.random.uniform(1, 5, n)
    })

    df["performance"] = np.where(
        (df["feedback_score"] > 4) & (df["attendance"] > 0.9),
        "High",
        np.where(df["feedback_score"] > 3, "Medium", "Low")
    )

    df.to_csv("data/raw/employee_data.csv", index=False)
    print("✅ Data generated")