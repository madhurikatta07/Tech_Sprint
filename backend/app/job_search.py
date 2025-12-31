import pandas as pd

def search_jobs(intent):
    df = pd.read_csv("data/jobs.csv")

    if intent["skill"] != "any":
        df = df[df["Job_Type"] == intent["skill"]]

    if intent["location"] != "any":
        df = df[df["Location"] == intent["location"]]

    return df.to_dict(orient="records")
