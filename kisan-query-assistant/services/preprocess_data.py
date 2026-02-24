import json
import pandas as pd

def preprocess():
    with open("data/raw_kcc.json", "r", encoding="utf-8") as f:
        data = json.load(f)

    df = pd.DataFrame(data)

    df = df.dropna()
    df = df.drop_duplicates()

    df.to_csv("data/clean_kcc.csv", index=False)

    print("Preprocessing complete. clean_kcc.csv created.")

if __name__ == "__main__":
    preprocess()